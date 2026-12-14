from datetime import date, datetime, timezone

from sqlalchemy.orm import validates

from models import db  # Adjust this to wherever your shared db is defined


class Student(db.Model):
    __tablename__ = "students"

    VALID_STATUSES = {"active", "left", "graduated", "archived"}

    id = db.Column(db.Integer, primary_key=True)

    admission_number = db.Column(
        db.String(30),
        nullable=False,
        unique=True,
    )

    full_name = db.Column(
        db.String(160),
        nullable=False,
    )

    # Optional until the institute confirms whether it needs this.
    date_of_birth = db.Column(
        db.Date,
        nullable=False,
    )

    admission_date = db.Column(
        db.Date,
        nullable=False,
        default=date.today,
    )

    status = db.Column(
        db.String(20),
        nullable=False,
        default="active",
    )

    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )

    updated_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    guardian_1_name = db.Column(db.String(120), nullable=False)
    guardian_1_relationship = db.Column(db.String(40), nullable=False)
    guardian_1_phone = db.Column(db.String(30), nullable=False)

    guardian_2_name = db.Column(db.String(120), nullable=True)
    guardian_2_relationship = db.Column(db.String(40), nullable=True)
    guardian_2_phone = db.Column(db.String(30), nullable=True)

    notes = db.Column(db.Text, nullable=True)

    @validates("status")
    def validate_status(self, _key, value):
        value = value.strip().lower()

        if value not in self.VALID_STATUSES:
            raise ValueError(
                f"Status must be one of: {', '.join(sorted(self.VALID_STATUSES))}"
            )

        return value

    def __repr__(self):
        return f"<Student {self.admission_number}: {self.full_name}>"


    def to_dict(self):
        return {
            "id": self.id,
            "admission_number": self.admission_number,
            "full_name": self.full_name,
            "date_of_birth": (
                self.date_of_birth.isoformat()
                if self.date_of_birth else None
            ),
            "admission_date": self.admission_date.isoformat(),
            "status": self.status,
            "guardian_1_name": self.guardian_1_name,
            "guardian_1_relationship": self.guardian_1_relationship,
            "guardian_1_phone": self.guardian_1_phone,
            "guardian_2_name": self.guardian_2_name,
            "guardian_2_relationship": self.guardian_2_relationship,
            "guardian_2_phone": self.guardian_2_phone,
            "additional_information": self.additional_information,
        }