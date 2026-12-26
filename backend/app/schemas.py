from pydantic import BaseModel


class Education(BaseModel):
    institution: str | None
    degree: str | None
    field: str | None
    end_year: int | None


class Experience(BaseModel):
    company: str | None
    role: str | None
    duration_months: int | None
    description: str | None


class Project(BaseModel):
    name: str | None
    description: str | None
    technologies: list[str]


class ParsedResume(BaseModel):
    name: str | None
    email: str | None
    phone: str | None
    summary: str | None
    skills: list[str]
    total_experience_years: float | None
    education: list[Education]
    experience: list[Experience]
    projects: list[Project]
    certifications: list[str]