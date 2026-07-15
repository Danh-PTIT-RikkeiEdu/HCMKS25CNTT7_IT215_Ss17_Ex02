from sqlalchemy import Column, String, Integer, Date, ForeignKey, Table
from sqlalchemy.orm import relationship

from app.database.database import Base


patient_medication_association = Table(
    "patient_medication",
    Base.metadata,
    Column("patient_id", Integer, ForeignKey("patients.id"), primary_key=True),
    Column("medication_id", Integer, ForeignKey("medications.id"), primary_key=True)
)


class DoctorModel(Base):
    __tablename__ = "doctors"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(150), nullable=False)
    specialty = Column(String(100), nullable=False)

    patient = relationship("PatientModel", back_populates="doctor")


class PatientModel(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    patient_code = Column(String(30), nullable=False, unique=True)

    doctor_id = Column(Integer, ForeignKey("doctors.id"))
    doctor = relationship("DoctorModel", back_populates="patient")

    insurance = relationship("InsuranceModel", back_populates="patient", uselist=False)

    medication = relationship("MedicationModel", back_populates="patient", secondary=patient_medication_association)


class InsuranceModel(Base):
    __tablename__ = "insurances"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    insurance_number = Column(String(30), nullable=False, unique=True)
    expiry_date = Column(Date, nullable=False)

    patient_id = Column(Integer, ForeignKey("patients.id"), unique=True)
    patient = relationship("PatientModel", back_populates="insurance")


class MedicationModel(Base):
    __tablename__ = "medications"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(255), nullable=False)

    patient = relationship("PatientModel", back_populates="medication", secondary=patient_medication_association)


