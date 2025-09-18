from PyQt5 import QtWidgets, uic
from sqlalchemy import TIMESTAMP, Column, Integer, String, create_engine, text
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATABASE_URL = "mysql+mysqlconnector://root:@localhost:3306/dht22_panama_hitek "
engine = create_engine(
    SQLALCHEMY_DATABASE_URL
    #SQLALCHEMY_DATABASE_URL
)

Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()

class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True)
    username = Column(String(50), unique=True, nullable=False)
    password = Column(String(50), nullable=False)
    created_at  = Column(TIMESTAMP(timezone=True), nullable=False, server_default=text('now()'))

# Crear tabla si no existe
Base.metadata.create_all(engine)


app = QtWidgets.QApplication([])    

login_entrar = uic.loadUi("Login.ui")  
citas_entrar = uic.loadUi("Citas.ui")



def login():
    name = login_entrar.txtuser.text()
    password = login_entrar.txtpass.text()
    
    
    if len(name)==0 or len(password) ==0 :
        print("ingrese datos")
        return
    
    usuario = session.query(Usuario).filter_by(username=name, password=password).first()    
        
    if usuario:
        print(f"datos correctos {usuario.username}")
        citas()
        return
    else:
        print("datos incorrectos")
        return

def citas():
    login_entrar.hide()
    citas_entrar.show()

def volver():
    login_entrar.show()
    citas_entrar.hide()


login()

login_entrar.Btn_login.clicked.connect(login)
citas_entrar.BtnAtras.clicked.connect(volver)



login_entrar.show() 
#citas.show()

app.exec()