from app.services.upload_service import upload_service, UploadService
from app.services.medgemma_service import medgemma_service, MedGemmaService
from app.services.extraction_service import extraction_service, ExtractionService
from app.services.report_service import report_service, ReportService

def get_upload_service() -> UploadService:
    return upload_service

def get_medgemma_service() -> MedGemmaService:
    return medgemma_service

def get_extraction_service() -> ExtractionService:
    return extraction_service

def get_report_service() -> ReportService:
    return report_service
