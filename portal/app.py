from pathlib import Path
import hashlib
import os
import base64
import oqs

from flask import Flask, render_template, request
from werkzeug.utils import secure_filename

from history import save_verification, get_history
from registry import init_registry, register_document, find_document


app = Flask(__name__)

PROJECT_DIR = Path(__file__).resolve().parent.parent

SIGNATURE_FILE = PROJECT_DIR / "signing" / "certificate.sig"
PUBLIC_KEY_FILE = PROJECT_DIR / "signing" / "public_key.bin"

PRIVATE_KEY_B64 = os.environ.get("SIGNING_PRIVATE_KEY_B64", "").strip()

PRIVATE_KEY_FILE = Path(
    os.environ.get(
        "SIGNING_PRIVATE_KEY_PATH",
        str(PROJECT_DIR / "signing" / "private_key.bin")
    )
)

app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024

# Initialize document registry
init_registry()


@app.route("/", methods=["GET", "POST"])
def home():

    result = ""
    status = ""

    records = get_history()

    total = len(records)

    successful = sum(
        1 for record in records
        if record["result"].startswith("SUCCESS")
    )

    failed = total - successful

    if request.method == "POST":

        pdf = request.files.get("pdf")

        if pdf is None or pdf.filename == "":
            result = "Please select a PDF file."
            status = "warning"

        elif not pdf.filename.lower().endswith(".pdf"):
            result = "Please upload a PDF file."
            status = "warning"

        else:
            try:
                pdf_data = pdf.read()

                if b"%PDF-" not in pdf_data[:1024]:
                    result = "Invalid PDF file."
                    status = "warning"

                else:
                    pdf_hash = hashlib.sha3_256(pdf_data).digest()

                    # Check registered documents first
                    registered = find_document(pdf_hash)

                    if registered:

                        signature = bytes(registered["signature"])
                        public_key = bytes(registered["public_key"])

                        with oqs.Signature("ML-DSA-65") as verifier:

                            valid = verifier.verify(
                                pdf_hash,
                                signature,
                                public_key
                            )

                        if valid:
                            result = "SUCCESS: Registered document verified!"
                            status = "success"

                        else:
                            result = "WARNING: Registered document signature is invalid!"
                            status = "warning"

                    # Check original sample certificate
                    elif SIGNATURE_FILE.exists() and PUBLIC_KEY_FILE.exists():

                        with open(SIGNATURE_FILE, "rb") as f:
                            signature = f.read()

                        with open(PUBLIC_KEY_FILE, "rb") as f:
                            public_key = f.read()

                        with oqs.Signature("ML-DSA-65") as verifier:

                            valid = verifier.verify(
                                pdf_hash,
                                signature,
                                public_key
                            )

                        if valid:
                            result = "SUCCESS: Original sample certificate verified!"
                            status = "success"

                        else:
                            result = "UNREGISTERED: This document is not registered."
                            status = "warning"

                    else:
                        result = "UNREGISTERED: This document is not registered."
                        status = "warning"

                save_verification(
                    secure_filename(pdf.filename),
                    result
                )

                records = get_history()

                total = len(records)

                successful = sum(
                    1 for record in records
                    if record["result"].startswith("SUCCESS")
                )

                failed = total - successful

            except Exception as error:

                print("Verification Error:", error)

                result = "Verification failed. Please try again."
                status = "warning"

    return render_template(
        "index.html",
        result=result,
        status=status,
        total=total,
        successful=successful,
        failed=failed,
        recent_records=records[:5]
    )


@app.route("/register", methods=["GET", "POST"])
def register():

    result = ""
    status = ""

    if request.method == "POST":

        admin_password = request.form.get("admin_password", "")
        configured_password = os.environ.get("ADMIN_PASSWORD")

        if not configured_password:
            result = "Registration is currently disabled."
            status = "warning"

        elif admin_password != configured_password:
            result = "Incorrect admin password."
            status = "warning"

        else:

            pdf = request.files.get("pdf")

            if pdf is None or pdf.filename == "":
                result = "Please select a PDF file."
                status = "warning"

            elif not pdf.filename.lower().endswith(".pdf"):
                result = "Please upload a PDF file."
                status = "warning"

            elif not PRIVATE_KEY_B64 and not PRIVATE_KEY_FILE.is_file():
                result = "Signing key is not available."
                status = "warning"

            elif not PUBLIC_KEY_FILE.is_file():
                result = "Public key is not available."
                status = "warning"

            else:

                try:
                    pdf_data = pdf.read()

                    if b"%PDF-" not in pdf_data[:1024]:
                        result = "Invalid PDF file."
                        status = "warning"

                    else:

                        pdf_hash = hashlib.sha3_256(pdf_data).digest()

                        # Read private key
                        if PRIVATE_KEY_B64:
                            private_key = base64.b64decode(PRIVATE_KEY_B64, validate=True)
                        elif PRIVATE_KEY_FILE.suffix == ".txt":
                            private_key = base64.b64decode(
                                PRIVATE_KEY_FILE.read_text(encoding="ascii").strip()
                            )
                        else:
                            private_key = PRIVATE_KEY_FILE.read_bytes()

                        # Read public key
                        with open(PUBLIC_KEY_FILE, "rb") as f:
                            public_key = f.read()

                        # Sign document using ML-DSA-65
                        with oqs.Signature(
                            "ML-DSA-65",
                            secret_key=private_key
                        ) as signer:

                            signature = signer.sign(pdf_hash)

                        # Save document in registry
                        saved = register_document(
                            secure_filename(pdf.filename),
                            pdf_hash,
                            signature,
                            public_key
                        )

                        if saved:
                            result = "SUCCESS: Document registered and digitally signed!"
                            status = "success"

                        else:
                            result = "This document is already registered."
                            status = "warning"

                except Exception as error:

                    print("Registration Error:", error)

                    result = "Document registration failed."
                    status = "warning"

    return render_template(
        "register.html",
        result=result,
        status=status
    )


@app.route("/history")
def history():

    records = get_history()

    total = len(records)

    successful = sum(
        1 for record in records
        if record["result"].startswith("SUCCESS")
    )

    failed = total - successful

    return render_template(
        "history.html",
        records=records,
        total=total,
        successful=successful,
        failed=failed
    )


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )
