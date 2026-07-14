from sqlalchemy import Column, Integer, String, Float, ForeignKey, Table
from sqlalchemy.orm import DeclarativeBase, relationship


class Base(DeclarativeBase):
    pass

package_truck = Table(
    "package_truck", Base.metadata,
    Column("package_id", Integer, ForeignKey("packages.id"), primary_key= True),
    Column("truck_id", Integer, ForeignKey("trucks.id"), primary_key= True)
)

class Warehouse(Base):
    __tablename__ = "warehouses"

    id = Column(Integer, primary_key= True, autoincrement= True)
    warehouse_name = Column(String(255), nullable= False)
    location = Column(String(255), nullable= False)

    package = relationship("Package", back_populates="warehouse")


class Package(Base):
    __tablename__ = "packages"

    id = Column(Integer, primary_key= True, autoincrement= True)
    package_code = Column(String(10), nullable= False, unique= True, index= True)
    weight = Column(Float)
    warehouse_id = Column(Integer, ForeignKey("warehouses.id"), nullable= False)

    warehouse = relationship("Warehouse", back_populates= "package")
    waybill = relationship("Waybill", back_populates= "package", uselist=False)
    truck = relationship("Truck", secondary= package_truck, back_populates= "package")



class Waybill(Base):
    __tablename__ = "waybills"

    id = Column(Integer, primary_key= True, autoincrement= True)
    tracking_number = Column(String(10), nullable= False, unique= True, index= True)
    shipping_status = Column(String(10), nullable= False)
    
    package_id = Column(Integer, ForeignKey("packages.id"), nullable= False, unique= True)
    package = relationship("Package", back_populates= "waybill")

class Truck(Base):
    __tablename__ = "trucks"

    id = Column(Integer, primary_key= True, autoincrement= True)
    license_plate = Column(String(10), nullable= False, unique= True, index= True)
    package = relationship("Package", secondary= package_truck, back_populates= "package")