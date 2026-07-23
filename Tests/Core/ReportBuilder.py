import json
from dataclasses import dataclass
from typing import Union

@dataclass
class TestCaseReport:
    TestName: str
    Url: str
    HttpMethod: str
    Input: Union[dict, str]
    StatusCode: int
    Output: Union[dict, str]
    AllAssertionsPassed: bool
    Description: str = ""
    BeforeImagePath: str = ""
    AfterImagePath: str = ""

def create_report(**kwargs):
    # Convertir Output a JSON string para evitar problemas de renderizado en FastReport
    if isinstance(kwargs.get("Output"), dict):
        kwargs["Output"] = json.dumps(kwargs["Output"], ensure_ascii=False, indent=2)
    
    # Convertir Input a JSON string también si es un diccionario
    if isinstance(kwargs.get("Input"), dict):
        kwargs["Input"] = json.dumps(kwargs["Input"], ensure_ascii=False, indent=2)
    
    return TestCaseReport(**kwargs)