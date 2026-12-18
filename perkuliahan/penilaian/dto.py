from dataclasses import dataclass

@dataclass(frozen=True)
class PenilaianTambahanCreateDTO:
    mahasiswa_id: int
    pertemuan_id: int
    point: int = 0
    keterangan: str = ""