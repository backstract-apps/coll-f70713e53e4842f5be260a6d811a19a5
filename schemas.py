from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Customers(BaseModel):
    name: Optional[str]=None
    contact_email: Optional[str]=None
    contact_phone: Optional[str]=None


class ReadCustomers(BaseModel):
    name: Optional[str]=None
    contact_email: Optional[str]=None
    contact_phone: Optional[str]=None
    class Config:
        from_attributes = True


class Providers(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None


class ReadProviders(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    class Config:
        from_attributes = True


class Services(BaseModel):
    provider_id: Optional[int]=None
    name: Optional[str]=None
    duration_minutes: Optional[int]=None
    cost: Optional[float]=None


class ReadServices(BaseModel):
    provider_id: Optional[int]=None
    name: Optional[str]=None
    duration_minutes: Optional[int]=None
    cost: Optional[float]=None
    class Config:
        from_attributes = True


class AvailableSlots(BaseModel):
    provider_id: Optional[int]=None
    service_id: Optional[int]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None
    is_booked: Optional[int]=None


class ReadAvailableSlots(BaseModel):
    provider_id: Optional[int]=None
    service_id: Optional[int]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None
    is_booked: Optional[int]=None
    class Config:
        from_attributes = True


class Appointments(BaseModel):
    customer_id: Optional[int]=None
    provider_id: Optional[int]=None
    service_id: Optional[int]=None
    slot_id: Optional[int]=None
    booking_time: Optional[Any]=None
    status: Optional[str]=None


class ReadAppointments(BaseModel):
    customer_id: Optional[int]=None
    provider_id: Optional[int]=None
    service_id: Optional[int]=None
    slot_id: Optional[int]=None
    booking_time: Optional[Any]=None
    status: Optional[str]=None
    class Config:
        from_attributes = True




class PutCustomersCustomerId(BaseModel):
    customer_id: Optional[int]=None
    name: Optional[str]=None
    contact_email: Optional[str]=None
    contact_phone: Optional[str]=None

    class Config:
        from_attributes = True



class PutAvailableSlotsSlotId(BaseModel):
    slot_id: Optional[int]=None
    provider_id: Optional[int]=None
    service_id: Optional[int]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    is_booked: Optional[int]=None

    class Config:
        from_attributes = True



class PostProviders(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None

    class Config:
        from_attributes = True



class PutProvidersProviderId(BaseModel):
    provider_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None

    class Config:
        from_attributes = True



class PostServices(BaseModel):
    provider_id: Optional[int]=None
    name: Optional[str]=None
    duration_minutes: Optional[int]=None
    cost: Optional[str]=None

    class Config:
        from_attributes = True



class PutServicesServiceId(BaseModel):
    service_id: Optional[int]=None
    provider_id: Optional[int]=None
    name: Optional[str]=None
    duration_minutes: Optional[int]=None
    cost: Optional[str]=None

    class Config:
        from_attributes = True



class PostAvailableSlots(BaseModel):
    provider_id: Optional[int]=None
    service_id: Optional[int]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    is_booked: Optional[int]=None

    class Config:
        from_attributes = True



class PostAppointments(BaseModel):
    customer_id: Optional[int]=None
    provider_id: Optional[int]=None
    service_id: Optional[int]=None
    slot_id: Optional[int]=None
    booking_time: Optional[str]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PutAppointmentsAppointmentId(BaseModel):
    appointment_id: Optional[int]=None
    customer_id: Optional[int]=None
    provider_id: Optional[int]=None
    service_id: Optional[int]=None
    slot_id: Optional[int]=None
    booking_time: Optional[str]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PostCustomers(BaseModel):
    name: Optional[str]=None
    contact_email: Optional[str]=None
    contact_phone: Optional[str]=None

    class Config:
        from_attributes = True

