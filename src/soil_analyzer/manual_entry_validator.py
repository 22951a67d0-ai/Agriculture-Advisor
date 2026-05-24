"""Validator for manual soil data entry"""

import json
from typing import Dict, Any, Tuple
from pydantic import ValidationError
from src.utils.validators import SoilAnalysisInput
from src.utils.logger import logger


class ManualEntryValidator:
    """Validate and process manual soil data entry"""
    
    @staticmethod
    def validate_json(json_data: str) -> Tuple[bool, Dict[str, Any], str]:
        """Validate JSON soil data"""
        try:
            data = json.loads(json_data)
            logger.info("JSON parsed successfully")
            return True, data, ""
        except json.JSONDecodeError as e:
            logger.error(f"JSON parsing error: {e}")
            return False, {}, str(e)
    
    @staticmethod
    def validate_soil_analysis(data: Dict[str, Any]) -> Tuple[bool, SoilAnalysisInput, str]:
        """Validate soil analysis input"""
        try:
            soil_input = SoilAnalysisInput(**data)
            logger.info("Soil data validation successful")
            return True, soil_input, ""
        except ValidationError as e:
            logger.error(f"Validation error: {e}")
            error_message = "; ".join(
                [f"{err['loc'][0]}: {err['msg']}" for err in e.errors()]
            )
            return False, None, error_message
    
    @staticmethod
    def get_schema() -> Dict[str, Any]:
        """Get JSON schema for soil analysis input"""
        return SoilAnalysisInput.model_json_schema()
    
    @staticmethod
    def validate_and_parse(json_data: str) -> Tuple[bool, SoilAnalysisInput, str]:
        """Complete validation pipeline"""
        is_valid, data, error = ManualEntryValidator.validate_json(json_data)
        
        if not is_valid:
            return False, None, error
        
        return ManualEntryValidator.validate_soil_analysis(data)