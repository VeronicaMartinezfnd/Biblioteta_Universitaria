from dataclasses import dataclass

class RegistroAtencion:
    def __init__(self, id_registro: str, carnet_alumno: str, nombre_empleado: str, codigo_usuario: str):
        self.id_registro = id_registro
        self.carnet_alumno = carnet_alumno
        self.bibliotecario = (nombre_empleado, codigo_usuario)
        self._recursos = []
        
    def calculo_total_recursos(self):
        pass
    
    def calculo_multa_prestamo_libro(self):
        pass
    
    def calculo_multa(self):
        pass

@dataclass (frozen=True)   
class Recurso:
    def __init__(self, id_registro: str, carnet_alumno: str, nombre_empleado: str, codigo_usuario: str):
        super().__init__(id_registro, carnet_alumno, nombre_empleado, codigo_usuario)
        
    def calculo_total_recursos(self, recurso: Recurso):
        if recurso > 4:
            raise ValueError("Límite de recursos por atención alcanzado")
        else:            
            self._recursos.append(recurso)
            