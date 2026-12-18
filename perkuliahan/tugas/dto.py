from dataclasses import dataclass

@dataclass(frozen=True)
class KirimTugasDTO:
    mahasiswa_id: int
    url: str = ""
    keterangan: str = "-"