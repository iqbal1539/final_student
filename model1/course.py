from database import Base
from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship


class Course(Base):
    __tablename__ = "course"

    id = Column(Integer, primary_key=True, autoincrement=True)
    # Links to the 'roll' column in the 'student' table
    student_roll = Column(String(50), ForeignKey("student.roll"), nullable=False)

    # Optional: Allows accessing the student object directly via course.student
    student = relationship("Student", back_populates="courses")

    