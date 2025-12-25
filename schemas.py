from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Contracts(BaseModel):
    service_name: Optional[str]=None
    version: Optional[str]=None
    openapi_spec_raw: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadContracts(BaseModel):
    service_name: Optional[str]=None
    version: Optional[str]=None
    openapi_spec_raw: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Services(BaseModel):
    contract_id: Optional[int]=None
    service_name: Optional[str]=None
    last_observed_dt: Optional[Any]=None
    is_monitoring_active: Optional[int]=None


class ReadServices(BaseModel):
    contract_id: Optional[int]=None
    service_name: Optional[str]=None
    last_observed_dt: Optional[Any]=None
    is_monitoring_active: Optional[int]=None
    class Config:
        from_attributes = True


class ObservedSchemas(BaseModel):
    service_id: Optional[int]=None
    method: Optional[str]=None
    path: Optional[str]=None
    inferred_schema_json: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadObservedSchemas(BaseModel):
    service_id: Optional[int]=None
    method: Optional[str]=None
    path: Optional[str]=None
    inferred_schema_json: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class DriftEvents(BaseModel):
    service_id: Optional[int]=None
    drift_type: Optional[str]=None
    field_path: Optional[str]=None
    occurrences: Optional[int]=None
    first_seen_dt: Optional[Any]=None


class ReadDriftEvents(BaseModel):
    service_id: Optional[int]=None
    drift_type: Optional[str]=None
    field_path: Optional[str]=None
    occurrences: Optional[int]=None
    first_seen_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PutContractsId(BaseModel):
    id: int = Field(...)
    service_name: Optional[str]=None
    version: Optional[str]=None
    openapi_spec_raw: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostServices(BaseModel):
    contract_id: Optional[int]=None
    service_name: Optional[str]=None
    last_observed_dt: Optional[str]=None
    is_monitoring_active: Optional[int]=None

    class Config:
        from_attributes = True



class PostDriftEvents(BaseModel):
    service_id: Optional[int]=None
    drift_type: Optional[str]=None
    field_path: Optional[str]=None
    occurrences: Optional[int]=None
    first_seen_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostObservedSchemas(BaseModel):
    service_id: Optional[int]=None
    method: Optional[str]=None
    path: Optional[str]=None
    inferred_schema_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostContracts(BaseModel):
    service_name: Optional[str]=None
    version: Optional[str]=None
    openapi_spec_raw: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutObservedSchemasId(BaseModel):
    id: int = Field(...)
    service_id: Optional[int]=None
    method: Optional[str]=None
    path: Optional[str]=None
    inferred_schema_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDriftEventsId(BaseModel):
    id: int = Field(...)
    service_id: Optional[int]=None
    drift_type: Optional[str]=None
    field_path: Optional[str]=None
    occurrences: Optional[int]=None
    first_seen_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutServicesId(BaseModel):
    id: int = Field(...)
    contract_id: Optional[int]=None
    service_name: Optional[str]=None
    last_observed_dt: Optional[str]=None
    is_monitoring_active: Optional[int]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetServicesIdQueryParams(BaseModel):
    """Query parameter validation for get_services_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDriftEventsIdQueryParams(BaseModel):
    """Query parameter validation for delete_drift_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDriftEventsIdQueryParams(BaseModel):
    """Query parameter validation for get_drift_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetObservedSchemasIdQueryParams(BaseModel):
    """Query parameter validation for get_observed_schemas_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetContractsIdQueryParams(BaseModel):
    """Query parameter validation for get_contracts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteObservedSchemasIdQueryParams(BaseModel):
    """Query parameter validation for delete_observed_schemas_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteContractsIdQueryParams(BaseModel):
    """Query parameter validation for delete_contracts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteServicesIdQueryParams(BaseModel):
    """Query parameter validation for delete_services_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
