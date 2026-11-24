from dataclasses import dataclass

@dataclass
class News:
    name:str
    description: str
    date: str
    contact: str = "+38 (000) 000-00-00"
    email: str = "jobs@comd.example"
