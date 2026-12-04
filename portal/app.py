from pathlib import Path
import hashlib
import oqs

from flask import Flask, render_template, request
from history import save_verification, get_history

app = Flask(__name__)

PROJECT_DIR = Path(__file__).resolve().parent.parent

SIGNATURE_FILE = PROJECT_DIR / "signing" / "certificate.sig"
PUBLIC_KEY_FILE = PROJECT_DIR / "signing" / "public_key.bin"

app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024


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

        elif not SIGNATURE_FILE.exists() or not PUBLIC_KEY_FILE.exists():
            result = "Signature files not found."
            status = "warning"

        else:
            try:
                pdf_data = pdf.read()

                pdf_hash = hashlib.sha3_256(pdf_data).digest()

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
                    result = "SUCCESS: Genuine certificate verified!"
                    status = "success"

                else:
                    result = "WARNING: Invalid or modified certificate!"
                    status = "warning"

                save_verification(pdf.filename, result)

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
    import os

    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=False)
