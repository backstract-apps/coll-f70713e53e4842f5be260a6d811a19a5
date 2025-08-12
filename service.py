from sqlalchemy.orm import Session, aliased
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_customers(db: Session):

    query = db.query(models.Customers)

    customers_all = query.all()
    customers_all = (
        [new_data.to_dict() for new_data in customers_all]
        if customers_all
        else customers_all
    )
    res = {
        "customers_all": customers_all,
    }
    return res


async def get_customers_customer_id(db: Session, customer_id: int):

    query = db.query(models.Customers)
    query = query.filter(and_(models.Customers.customer_id == customer_id))

    customers_one = query.first()

    customers_one = (
        (
            customers_one.to_dict()
            if hasattr(customers_one, "to_dict")
            else vars(customers_one)
        )
        if customers_one
        else customers_one
    )

    res = {
        "customers_one": customers_one,
    }
    return res


async def put_customers_customer_id(
    db: Session, raw_data: schemas.PutCustomersCustomerId
):
    customer_id: int = raw_data.customer_id
    name: str = raw_data.name
    contact_email: str = raw_data.contact_email
    contact_phone: str = raw_data.contact_phone

    query = db.query(models.Customers)
    query = query.filter(and_(models.Customers.customer_id == customer_id))
    customers_edited_record = query.first()

    if customers_edited_record:
        for key, value in {
            "name": name,
            "customer_id": customer_id,
            "contact_email": contact_email,
            "contact_phone": contact_phone,
        }.items():
            setattr(customers_edited_record, key, value)

        db.commit()
        db.refresh(customers_edited_record)

        customers_edited_record = (
            customers_edited_record.to_dict()
            if hasattr(customers_edited_record, "to_dict")
            else vars(customers_edited_record)
        )
    res = {
        "customers_edited_record": customers_edited_record,
    }
    return res


async def delete_customers_customer_id(db: Session, customer_id: int):

    query = db.query(models.Customers)
    query = query.filter(and_(models.Customers.customer_id == customer_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        customers_deleted = record_to_delete.to_dict()
    else:
        customers_deleted = record_to_delete
    res = {
        "customers_deleted": customers_deleted,
    }
    return res


async def get_providers(db: Session):

    query = db.query(models.Providers)

    providers_all = query.all()
    providers_all = (
        [new_data.to_dict() for new_data in providers_all]
        if providers_all
        else providers_all
    )
    res = {
        "providers_all": providers_all,
    }
    return res


async def put_available_slots_slot_id(
    db: Session, raw_data: schemas.PutAvailableSlotsSlotId
):
    slot_id: int = raw_data.slot_id
    provider_id: int = raw_data.provider_id
    service_id: int = raw_data.service_id
    start_time: str = raw_data.start_time
    end_time: str = raw_data.end_time
    is_booked: int = raw_data.is_booked

    query = db.query(models.AvailableSlots)
    query = query.filter(and_(models.AvailableSlots.slot_id == slot_id))
    available_slots_edited_record = query.first()

    if available_slots_edited_record:
        for key, value in {
            "slot_id": slot_id,
            "end_time": end_time,
            "is_booked": is_booked,
            "service_id": service_id,
            "start_time": start_time,
            "provider_id": provider_id,
        }.items():
            setattr(available_slots_edited_record, key, value)

        db.commit()
        db.refresh(available_slots_edited_record)

        available_slots_edited_record = (
            available_slots_edited_record.to_dict()
            if hasattr(available_slots_edited_record, "to_dict")
            else vars(available_slots_edited_record)
        )
    res = {
        "available_slots_edited_record": available_slots_edited_record,
    }
    return res


async def get_providers_provider_id(db: Session, provider_id: int):

    query = db.query(models.Providers)
    query = query.filter(and_(models.Providers.provider_id == provider_id))

    providers_one = query.first()

    providers_one = (
        (
            providers_one.to_dict()
            if hasattr(providers_one, "to_dict")
            else vars(providers_one)
        )
        if providers_one
        else providers_one
    )

    res = {
        "providers_one": providers_one,
    }
    return res


async def post_providers(db: Session, raw_data: schemas.PostProviders):
    name: str = raw_data.name
    description: str = raw_data.description

    record_to_be_added = {"name": name, "description": description}
    new_providers = models.Providers(**record_to_be_added)
    db.add(new_providers)
    db.commit()
    db.refresh(new_providers)
    providers_inserted_record = new_providers.to_dict()

    res = {
        "providers_inserted_record": providers_inserted_record,
    }
    return res


async def put_providers_provider_id(
    db: Session, raw_data: schemas.PutProvidersProviderId
):
    provider_id: int = raw_data.provider_id
    name: str = raw_data.name
    description: str = raw_data.description

    query = db.query(models.Providers)
    query = query.filter(and_(models.Providers.provider_id == provider_id))
    providers_edited_record = query.first()

    if providers_edited_record:
        for key, value in {
            "name": name,
            "description": description,
            "provider_id": provider_id,
        }.items():
            setattr(providers_edited_record, key, value)

        db.commit()
        db.refresh(providers_edited_record)

        providers_edited_record = (
            providers_edited_record.to_dict()
            if hasattr(providers_edited_record, "to_dict")
            else vars(providers_edited_record)
        )
    res = {
        "providers_edited_record": providers_edited_record,
    }
    return res


async def delete_providers_provider_id(db: Session, provider_id: int):

    query = db.query(models.Providers)
    query = query.filter(and_(models.Providers.provider_id == provider_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        providers_deleted = record_to_delete.to_dict()
    else:
        providers_deleted = record_to_delete
    res = {
        "providers_deleted": providers_deleted,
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
        "services_all": services_all,
    }
    return res


async def get_services_service_id(db: Session, service_id: int):

    query = db.query(models.Services)
    query = query.filter(and_(models.Services.service_id == service_id))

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
        "services_one": services_one,
    }
    return res


async def post_services(db: Session, raw_data: schemas.PostServices):
    provider_id: int = raw_data.provider_id
    name: str = raw_data.name
    duration_minutes: int = raw_data.duration_minutes
    cost: str = raw_data.cost

    record_to_be_added = {
        "cost": cost,
        "name": name,
        "provider_id": provider_id,
        "duration_minutes": duration_minutes,
    }
    new_services = models.Services(**record_to_be_added)
    db.add(new_services)
    db.commit()
    db.refresh(new_services)
    services_inserted_record = new_services.to_dict()

    res = {
        "services_inserted_record": services_inserted_record,
    }
    return res


async def put_services_service_id(db: Session, raw_data: schemas.PutServicesServiceId):
    service_id: int = raw_data.service_id
    provider_id: int = raw_data.provider_id
    name: str = raw_data.name
    duration_minutes: int = raw_data.duration_minutes
    cost: str = raw_data.cost

    query = db.query(models.Services)
    query = query.filter(and_(models.Services.service_id == service_id))
    services_edited_record = query.first()

    if services_edited_record:
        for key, value in {
            "cost": cost,
            "name": name,
            "service_id": service_id,
            "provider_id": provider_id,
            "duration_minutes": duration_minutes,
        }.items():
            setattr(services_edited_record, key, value)

        db.commit()
        db.refresh(services_edited_record)

        services_edited_record = (
            services_edited_record.to_dict()
            if hasattr(services_edited_record, "to_dict")
            else vars(services_edited_record)
        )
    res = {
        "services_edited_record": services_edited_record,
    }
    return res


async def delete_services_service_id(db: Session, service_id: int):

    query = db.query(models.Services)
    query = query.filter(and_(models.Services.service_id == service_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        services_deleted = record_to_delete.to_dict()
    else:
        services_deleted = record_to_delete
    res = {
        "services_deleted": services_deleted,
    }
    return res


async def get_available_slots(db: Session):

    query = db.query(models.AvailableSlots)

    available_slots_all = query.all()
    available_slots_all = (
        [new_data.to_dict() for new_data in available_slots_all]
        if available_slots_all
        else available_slots_all
    )
    res = {
        "available_slots_all": available_slots_all,
    }
    return res


async def get_available_slots_slot_id(db: Session, slot_id: int):

    query = db.query(models.AvailableSlots)
    query = query.filter(and_(models.AvailableSlots.slot_id == slot_id))

    available_slots_one = query.first()

    available_slots_one = (
        (
            available_slots_one.to_dict()
            if hasattr(available_slots_one, "to_dict")
            else vars(available_slots_one)
        )
        if available_slots_one
        else available_slots_one
    )

    res = {
        "available_slots_one": available_slots_one,
    }
    return res


async def post_available_slots(db: Session, raw_data: schemas.PostAvailableSlots):
    provider_id: int = raw_data.provider_id
    service_id: int = raw_data.service_id
    start_time: str = raw_data.start_time
    end_time: str = raw_data.end_time
    is_booked: int = raw_data.is_booked

    record_to_be_added = {
        "end_time": end_time,
        "is_booked": is_booked,
        "service_id": service_id,
        "start_time": start_time,
        "provider_id": provider_id,
    }
    new_available_slots = models.AvailableSlots(**record_to_be_added)
    db.add(new_available_slots)
    db.commit()
    db.refresh(new_available_slots)
    available_slots_inserted_record = new_available_slots.to_dict()

    res = {
        "available_slots_inserted_record": available_slots_inserted_record,
    }
    return res


async def delete_available_slots_slot_id(db: Session, slot_id: int):

    query = db.query(models.AvailableSlots)
    query = query.filter(and_(models.AvailableSlots.slot_id == slot_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        available_slots_deleted = record_to_delete.to_dict()
    else:
        available_slots_deleted = record_to_delete
    res = {
        "available_slots_deleted": available_slots_deleted,
    }
    return res


async def get_appointments(db: Session):

    query = db.query(models.Appointments)

    appointments_all = query.all()
    appointments_all = (
        [new_data.to_dict() for new_data in appointments_all]
        if appointments_all
        else appointments_all
    )
    res = {
        "appointments_all": appointments_all,
    }
    return res


async def get_appointments_appointment_id(db: Session, appointment_id: int):

    query = db.query(models.Appointments)
    query = query.filter(and_(models.Appointments.appointment_id == appointment_id))

    appointments_one = query.first()

    appointments_one = (
        (
            appointments_one.to_dict()
            if hasattr(appointments_one, "to_dict")
            else vars(appointments_one)
        )
        if appointments_one
        else appointments_one
    )

    res = {
        "appointments_one": appointments_one,
    }
    return res


async def post_appointments(db: Session, raw_data: schemas.PostAppointments):
    customer_id: int = raw_data.customer_id
    provider_id: int = raw_data.provider_id
    service_id: int = raw_data.service_id
    slot_id: int = raw_data.slot_id
    booking_time: str = raw_data.booking_time
    status: str = raw_data.status

    record_to_be_added = {
        "status": status,
        "slot_id": slot_id,
        "service_id": service_id,
        "customer_id": customer_id,
        "provider_id": provider_id,
        "booking_time": booking_time,
    }
    new_appointments = models.Appointments(**record_to_be_added)
    db.add(new_appointments)
    db.commit()
    db.refresh(new_appointments)
    appointments_inserted_record = new_appointments.to_dict()

    res = {
        "appointments_inserted_record": appointments_inserted_record,
    }
    return res


async def put_appointments_appointment_id(
    db: Session, raw_data: schemas.PutAppointmentsAppointmentId
):
    appointment_id: int = raw_data.appointment_id
    customer_id: int = raw_data.customer_id
    provider_id: int = raw_data.provider_id
    service_id: int = raw_data.service_id
    slot_id: int = raw_data.slot_id
    booking_time: str = raw_data.booking_time
    status: str = raw_data.status

    query = db.query(models.Appointments)
    query = query.filter(and_(models.Appointments.appointment_id == appointment_id))
    appointments_edited_record = query.first()

    if appointments_edited_record:
        for key, value in {
            "status": status,
            "slot_id": slot_id,
            "service_id": service_id,
            "customer_id": customer_id,
            "provider_id": provider_id,
            "booking_time": booking_time,
            "appointment_id": appointment_id,
        }.items():
            setattr(appointments_edited_record, key, value)

        db.commit()
        db.refresh(appointments_edited_record)

        appointments_edited_record = (
            appointments_edited_record.to_dict()
            if hasattr(appointments_edited_record, "to_dict")
            else vars(appointments_edited_record)
        )
    res = {
        "appointments_edited_record": appointments_edited_record,
    }
    return res


async def delete_appointments_appointment_id(db: Session, appointment_id: int):

    query = db.query(models.Appointments)
    query = query.filter(and_(models.Appointments.appointment_id == appointment_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        appointments_deleted = record_to_delete.to_dict()
    else:
        appointments_deleted = record_to_delete
    res = {
        "appointments_deleted": appointments_deleted,
    }
    return res


async def post_customers(db: Session, raw_data: schemas.PostCustomers):
    name: str = raw_data.name
    contact_email: str = raw_data.contact_email
    contact_phone: str = raw_data.contact_phone

    record_to_be_added = {
        "name": name,
        "contact_email": contact_email,
        "contact_phone": contact_phone,
    }
    new_customers = models.Customers(**record_to_be_added)
    db.add(new_customers)
    db.commit()
    db.refresh(new_customers)
    customers_inserted_record = new_customers.to_dict()

    try:
        person = {"name": "Alice", "age": 30, "city": "New York"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    name = person.get("name")
    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "value": {"vdsv": customers_inserted_record},
        "value2": name,
    }
    return res
