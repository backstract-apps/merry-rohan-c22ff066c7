from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Contracts(Base):
    __tablename__ = 'contracts'
    id = Column(Integer, primary_key=True, autoincrement=True )
    service_name = Column(String, primary_key=False )
    version = Column(String, primary_key=False )
    openapi_spec_raw = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Services(Base):
    __tablename__ = 'services'
    id = Column(Integer, primary_key=True, autoincrement=True )
    contract_id = Column(Integer, primary_key=False )
    service_name = Column(String, primary_key=False )
    last_observed_dt = Column(DateTime, primary_key=False )
    is_monitoring_active = Column(Integer, primary_key=False )


class ObservedSchemas(Base):
    __tablename__ = 'observed_schemas'
    id = Column(Integer, primary_key=True, autoincrement=True )
    service_id = Column(Integer, primary_key=False )
    method = Column(String, primary_key=False )
    path = Column(String, primary_key=False )
    inferred_schema_json = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class DriftEvents(Base):
    __tablename__ = 'drift_events'
    id = Column(Integer, primary_key=True, autoincrement=True )
    service_id = Column(Integer, primary_key=False )
    drift_type = Column(String, primary_key=False )
    field_path = Column(String, primary_key=False )
    occurrences = Column(Integer, primary_key=False )
    first_seen_dt = Column(DateTime, primary_key=False )


