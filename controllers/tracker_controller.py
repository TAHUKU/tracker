from services.phone_service import analyze_number
from utils.validator import validate_number
from models.history_models import save_history
from database.db import save_history

class TrackerController:
    def track(self, number):
        if not number:
            return {"error": "Nomor tidak boleh kosong"}

        if not validate_number(number):
            return {"error": "Format nomor tidak valid"}

        try:
            result = analyze_number(number)
            # tambahkan nomor ke data
            # result["number"] = number
            # simpan ke database
            save_history(result)

            return result
        except Exception as e:
            return {"error": str(e)}
