from sqlalchemy import Column, Integer, String

from app.database import Base


class Kegiatan(Base):

    __tablename__ = "kegiatan"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    judul = Column(String)

    tanggal = Column(String)

    hari = Column(String)

    waktu = Column(String)

    tempat = Column(String)

    banner = Column(String)