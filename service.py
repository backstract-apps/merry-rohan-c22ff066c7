from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def put_contracts_id(db: Session, raw_data: schemas.PutContractsId):
    id: int = raw_data.id
    service_name: str = raw_data.service_name
    version: str = raw_data.version
    openapi_spec_raw: str = raw_data.openapi_spec_raw
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Contracts)
    query = query.filter(and_(models.Contracts.id == id))
    contracts_edited_record = query.first()

    if contracts_edited_record:
        for key, value in {
            "id": id,
            "version": version,
            "service_name": service_name,
            "created_at_dt": created_at_dt,
            "openapi_spec_raw": openapi_spec_raw,
        }.items():
            setattr(contracts_edited_record, key, value)

        db.commit()

        # db.refresh(contracts_edited_record)

        contracts_edited_record = (
            contracts_edited_record.to_dict()
            if hasattr(contracts_edited_record, "to_dict")
            else vars(contracts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contracts_edited_record": contracts_edited_record},
    }
    return res


async def get_services(db: Session):

    query = db.query(models.Services)

    services_all = query.all()
    services_all = (
        [new_data.to_dict() for new_data in services_all]
        if services_all
        else services_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"services_all": services_all},
    }
    return res


async def post_services(db: Session, raw_data: schemas.PostServices):
    contract_id: int = raw_data.contract_id
    service_name: str = raw_data.service_name
    last_observed_dt: str = convert_to_datetime(raw_data.last_observed_dt)
    is_monitoring_active: int = raw_data.is_monitoring_active

    record_to_be_added = {
        "contract_id": contract_id,
        "service_name": service_name,
        "last_observed_dt": last_observed_dt,
        "is_monitoring_active": is_monitoring_active,
    }
    new_services = models.Services(**record_to_be_added)
    db.add(new_services)
    db.commit()
    # db.refresh(new_services)
    services_inserted_record = new_services.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"services_inserted_record": services_inserted_record},
    }
    return res


async def get_observed_schemas(db: Session):

    query = db.query(models.ObservedSchemas)

    observed_schemas_all = query.all()
    observed_schemas_all = (
        [new_data.to_dict() for new_data in observed_schemas_all]
        if observed_schemas_all
        else observed_schemas_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"observed_schemas_all": observed_schemas_all},
    }
    return res


async def get_drift_events(db: Session):

    query = db.query(models.DriftEvents)

    drift_events_all = query.all()
    drift_events_all = (
        [new_data.to_dict() for new_data in drift_events_all]
        if drift_events_all
        else drift_events_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"drift_events_all": drift_events_all},
    }
    return res


async def get_contracts(db: Session):

    query = db.query(models.Contracts)

    contracts_all = query.all()
    contracts_all = (
        [new_data.to_dict() for new_data in contracts_all]
        if contracts_all
        else contracts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contracts_all": contracts_all},
    }
    return res


async def get_services_id(db: Session, id: int):

    query = db.query(models.Services)
    query = query.filter(and_(models.Services.id == id))

    services_one = query.first()

    services_one = (
        (
            services_one.to_dict()
            if hasattr(services_one, "to_dict")
            else vars(services_one)
        )
        if services_one
        else services_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"services_one": services_one},
    }
    return res


async def delete_drift_events_id(db: Session, id: int):

    query = db.query(models.DriftEvents)
    query = query.filter(and_(models.DriftEvents.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        drift_events_deleted = record_to_delete.to_dict()
    else:
        drift_events_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"drift_events_deleted": drift_events_deleted},
    }
    return res


async def get_drift_events_id(db: Session, id: int):

    query = db.query(models.DriftEvents)
    query = query.filter(and_(models.DriftEvents.id == id))

    drift_events_one = query.first()

    drift_events_one = (
        (
            drift_events_one.to_dict()
            if hasattr(drift_events_one, "to_dict")
            else vars(drift_events_one)
        )
        if drift_events_one
        else drift_events_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"drift_events_one": drift_events_one},
    }
    return res


async def get_observed_schemas_id(db: Session, id: int):

    query = db.query(models.ObservedSchemas)
    query = query.filter(and_(models.ObservedSchemas.id == id))

    observed_schemas_one = query.first()

    observed_schemas_one = (
        (
            observed_schemas_one.to_dict()
            if hasattr(observed_schemas_one, "to_dict")
            else vars(observed_schemas_one)
        )
        if observed_schemas_one
        else observed_schemas_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"observed_schemas_one": observed_schemas_one},
    }
    return res


async def get_contracts_id(db: Session, id: int):

    query = db.query(models.Contracts)
    query = query.filter(and_(models.Contracts.id == id))

    contracts_one = query.first()

    contracts_one = (
        (
            contracts_one.to_dict()
            if hasattr(contracts_one, "to_dict")
            else vars(contracts_one)
        )
        if contracts_one
        else contracts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contracts_one": contracts_one},
    }
    return res


async def post_drift_events(db: Session, raw_data: schemas.PostDriftEvents):
    service_id: int = raw_data.service_id
    drift_type: str = raw_data.drift_type
    field_path: str = raw_data.field_path
    occurrences: int = raw_data.occurrences
    first_seen_dt: str = convert_to_datetime(raw_data.first_seen_dt)

    record_to_be_added = {
        "drift_type": drift_type,
        "field_path": field_path,
        "service_id": service_id,
        "occurrences": occurrences,
        "first_seen_dt": first_seen_dt,
    }
    new_drift_events = models.DriftEvents(**record_to_be_added)
    db.add(new_drift_events)
    db.commit()
    # db.refresh(new_drift_events)
    drift_events_inserted_record = new_drift_events.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"drift_events_inserted_record": drift_events_inserted_record},
    }
    return res


async def post_observed_schemas(db: Session, raw_data: schemas.PostObservedSchemas):
    service_id: int = raw_data.service_id
    method: str = raw_data.method
    path: str = raw_data.path
    inferred_schema_json: str = raw_data.inferred_schema_json
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "path": path,
        "method": method,
        "service_id": service_id,
        "created_at_dt": created_at_dt,
        "inferred_schema_json": inferred_schema_json,
    }
    new_observed_schemas = models.ObservedSchemas(**record_to_be_added)
    db.add(new_observed_schemas)
    db.commit()
    # db.refresh(new_observed_schemas)
    observed_schemas_inserted_record = new_observed_schemas.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"observed_schemas_inserted_record": observed_schemas_inserted_record},
    }
    return res


async def post_contracts(db: Session, raw_data: schemas.PostContracts):
    service_name: str = raw_data.service_name
    version: str = raw_data.version
    openapi_spec_raw: str = raw_data.openapi_spec_raw
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "version": version,
        "service_name": service_name,
        "created_at_dt": created_at_dt,
        "openapi_spec_raw": openapi_spec_raw,
    }
    new_contracts = models.Contracts(**record_to_be_added)
    db.add(new_contracts)
    db.commit()
    # db.refresh(new_contracts)
    contracts_inserted_record = new_contracts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contracts_inserted_record": contracts_inserted_record},
    }
    return res


async def put_observed_schemas_id(db: Session, raw_data: schemas.PutObservedSchemasId):
    id: int = raw_data.id
    service_id: int = raw_data.service_id
    method: str = raw_data.method
    path: str = raw_data.path
    inferred_schema_json: str = raw_data.inferred_schema_json
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ObservedSchemas)
    query = query.filter(and_(models.ObservedSchemas.id == id))
    observed_schemas_edited_record = query.first()

    if observed_schemas_edited_record:
        for key, value in {
            "id": id,
            "path": path,
            "method": method,
            "service_id": service_id,
            "created_at_dt": created_at_dt,
            "inferred_schema_json": inferred_schema_json,
        }.items():
            setattr(observed_schemas_edited_record, key, value)

        db.commit()

        # db.refresh(observed_schemas_edited_record)

        observed_schemas_edited_record = (
            observed_schemas_edited_record.to_dict()
            if hasattr(observed_schemas_edited_record, "to_dict")
            else vars(observed_schemas_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"observed_schemas_edited_record": observed_schemas_edited_record},
    }
    return res


async def put_drift_events_id(db: Session, raw_data: schemas.PutDriftEventsId):
    id: int = raw_data.id
    service_id: int = raw_data.service_id
    drift_type: str = raw_data.drift_type
    field_path: str = raw_data.field_path
    occurrences: int = raw_data.occurrences
    first_seen_dt: str = convert_to_datetime(raw_data.first_seen_dt)

    query = db.query(models.DriftEvents)
    query = query.filter(and_(models.DriftEvents.id == id))
    drift_events_edited_record = query.first()

    if drift_events_edited_record:
        for key, value in {
            "id": id,
            "drift_type": drift_type,
            "field_path": field_path,
            "service_id": service_id,
            "occurrences": occurrences,
            "first_seen_dt": first_seen_dt,
        }.items():
            setattr(drift_events_edited_record, key, value)

        db.commit()

        # db.refresh(drift_events_edited_record)

        drift_events_edited_record = (
            drift_events_edited_record.to_dict()
            if hasattr(drift_events_edited_record, "to_dict")
            else vars(drift_events_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"drift_events_edited_record": drift_events_edited_record},
    }
    return res


async def put_services_id(db: Session, raw_data: schemas.PutServicesId):
    id: int = raw_data.id
    contract_id: int = raw_data.contract_id
    service_name: str = raw_data.service_name
    last_observed_dt: str = convert_to_datetime(raw_data.last_observed_dt)
    is_monitoring_active: int = raw_data.is_monitoring_active

    query = db.query(models.Services)
    query = query.filter(and_(models.Services.id == id))
    services_edited_record = query.first()

    if services_edited_record:
        for key, value in {
            "id": id,
            "contract_id": contract_id,
            "service_name": service_name,
            "last_observed_dt": last_observed_dt,
            "is_monitoring_active": is_monitoring_active,
        }.items():
            setattr(services_edited_record, key, value)

        db.commit()

        # db.refresh(services_edited_record)

        services_edited_record = (
            services_edited_record.to_dict()
            if hasattr(services_edited_record, "to_dict")
            else vars(services_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"services_edited_record": services_edited_record},
    }
    return res


async def delete_observed_schemas_id(db: Session, id: int):

    query = db.query(models.ObservedSchemas)
    query = query.filter(and_(models.ObservedSchemas.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        observed_schemas_deleted = record_to_delete.to_dict()
    else:
        observed_schemas_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"observed_schemas_deleted": observed_schemas_deleted},
    }
    return res


async def delete_contracts_id(db: Session, id: int):

    query = db.query(models.Contracts)
    query = query.filter(and_(models.Contracts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        contracts_deleted = record_to_delete.to_dict()
    else:
        contracts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contracts_deleted": contracts_deleted},
    }
    return res


async def delete_services_id(db: Session, id: int):

    query = db.query(models.Services)
    query = query.filter(and_(models.Services.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        services_deleted = record_to_delete.to_dict()
    else:
        services_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"services_deleted": services_deleted},
    }
    return res
