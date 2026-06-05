import json
from fastapi import HTTPException, status
from pydantic import ValidationError
from app.models.schemas import MRIFindings
from app.utils.logger import logger

class ExtractionService:
    def extract_findings(self, raw_content: str) -> MRIFindings:
        """
        Parses, cleans, and validates the raw JSON string from MedGemma into an MRIFindings Pydantic object.
        """
        logger.info("Extracting and validating structured findings from model output")
        
        # Clean potential markdown block formatting from model response
        cleaned_content = raw_content.strip()
        if cleaned_content.startswith("```json"):
            cleaned_content = cleaned_content[7:]
        elif cleaned_content.startswith("```"):
            cleaned_content = cleaned_content[3:]
            
        if cleaned_content.endswith("```"):
            cleaned_content = cleaned_content[:-3]
            
        cleaned_content = cleaned_content.strip()

        try:
            # Parse to dict first to allow flexible pre-processing/repairs
            findings_data = json.loads(cleaned_content)
            
            # Robust self-healing/normalization checks
            # 1. Normalize 'abnormal_findings' to be a list of strings
            abnormal_findings = findings_data.get("abnormal_findings", [])
            if isinstance(abnormal_findings, str):
                # If model returned a single comma-separated string or a single item string
                if "," in abnormal_findings:
                    findings_data["abnormal_findings"] = [item.strip() for item in abnormal_findings.split(",")]
                else:
                    findings_data["abnormal_findings"] = [abnormal_findings.strip()]
            elif not isinstance(abnormal_findings, list):
                # If it's some other non-list type, convert to string list
                findings_data["abnormal_findings"] = [str(abnormal_findings)]

            # 2. Normalize 'severity' to capitalize/format nicely
            severity = findings_data.get("severity", "Normal")
            if severity is None:
                findings_data["severity"] = "Normal"
            else:
                findings_data["severity"] = str(severity).strip().capitalize()

            # 3. Normalize 'anatomy'
            anatomy = findings_data.get("anatomy", "")
            if anatomy is None or anatomy == "":
                findings_data["anatomy"] = "Not Assessed"
            else:
                findings_data["anatomy"] = str(anatomy).strip()

            # 4. Normalize 'lesion_location'
            lesion_location = findings_data.get("lesion_location")
            if lesion_location is not None:
                lesion_location_str = str(lesion_location).strip()
                # Treat empty string or "none"/"null" equivalents as None
                if lesion_location_str.lower() in {"", "none", "null", "not applicable", "n/a"}:
                    findings_data["lesion_location"] = None
                else:
                    findings_data["lesion_location"] = lesion_location_str
            else:
                findings_data["lesion_location"] = None

            # Validate against Pydantic schema
            findings = MRIFindings.model_validate(findings_data)
            logger.info("Successfully validated and structured findings.")
            return findings

        except json.JSONDecodeError as jde:
            logger.error(f"Failed to parse raw content as JSON. Content: {cleaned_content}. Error: {jde}")
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail=f"Failed to decode JSON from model response: {str(jde)}. Raw output: {raw_content}"
            )
        except ValidationError as ve:
            logger.error(f"Pydantic validation failed for findings data: {ve}")
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail=f"Structured findings validation failed: {ve.errors()}"
            )
        except Exception as e:
            logger.error(f"Unexpected error during findings extraction: {e}")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"An error occurred while structured extraction: {str(e)}"
            )

extraction_service = ExtractionService()
