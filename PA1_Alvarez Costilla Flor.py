from abc import ABC, abstractmethod
class Cliente: #definición atributos de la clase cliente
    """Clase que representa a un cliente del servicio de agua."""
    def __init__(self, Nombre, Id_cliente,Correo, Direccion):
        """Inicializa un nuevo cliente con sus datos personales.
        Atributos:
            Nombre: nombre completo del cliente
            Id_cliente: identificador unico del cliente
            Correo: correo electronico del cliente
            Direccion: direccion del domicilio del cliente
        """
        self.__Nombre = Nombre        
        self.__Id_cliente = Id_cliente  
        self.__Correo = Correo        
        self.__Direccion = Direccion
#metodos de la clase cliente (getters y setters)
    """Retorna los atributos mediante getters."""
    def get__Nombre(self):
        return self.__Nombre
    def get__Id_cliente(self):
        return self.__Id_cliente
    def get__Correo(self):
        return self.__Correo
    def get__Direccion(self):
        return self.__Direccion
    """Establece el nombre, id cliente, correo y direccion del cliente."""
    def set__Nombre(self, Nombre):
        self.__Nombre = Nombre
    def set__Id_cliente(self, Id_cliente):
        self.__Id_cliente = Id_cliente
    def set__Correo(self, Correo):
        self.__Correo = Correo
    def set__Direccion(self, Direccion):
        self.__Direccion = Direccion

#metodos adicionales de la clase cliente
    def Registrardatos(self):
        """Muestra por pantalla todos los datos del cliente."""
        print(f"Nombre: {self.__Nombre}")        
        print(f"Id_cliente: {self.__Id_cliente}") 
        print(f"Correo: {self.__Correo}")         
        print(f"Direccion: {self.__Direccion}") 

    def actualizarDatos(self, Nombre, Id_cliente, Correo, Direccion):
        """Actualiza todos los datos del cliente.
        Atributos:
            Nombre: nuevo nombre del cliente
            Id_cliente: nuevo ID del cliente
            Correo: nuevo correo del cliente
            Direccion: nueva direccion del cliente
        """
        self.__Nombre = Nombre
        self.__Id_cliente = Id_cliente
        self.__Correo = Correo
        self.__Direccion = Direccion
        print("Datos del cliente actualizados exitosamente.")

#clase servicio de agua con sus atributos y metodos
#es una clase abstrata para todo los servicios de agua que se puedan implementar en el futuro
class ServicioAgua(ABC):
    """Clase abstracta base para todos los servicios de agua.
    No se puede instanciar directamente, solo se hereda.
    Aplica abstraccion: obliga a las subclases a implementar procesar().
    """
    def __init__(self,Id_servicio, FechaRegistro, Estado, Cliente):
        """Inicializa los atributos comunes de todo servicio de agua.
        Atributos:
            Id_servicio: identificador unico del servicio
            FechaRegistro: fecha en que se registro el servicio
            Estado: estado actual del servicio
            Cliente: objeto Cliente asociado al servicio
        """
        self.__Id_servicio = Id_servicio
        self.__FechaRegistro = FechaRegistro
        self.__Estado = Estado
        self.__cliente = Cliente
    """Retorna y establece los atributos mediante getters y setters."""
    def get__Id_servicio(self):
        return self.__Id_servicio
    def get__FechaRegistro(self):
        return self.__FechaRegistro
    def get__Estado(self):
        return self.__Estado
    def get__Cliente(self):
        return self.__cliente
    def set__Id_servicio(self, Id_servicio):
        self.__Id_servicio = Id_servicio
    def set__FechaRegistro(self, FechaRegistro):
        self.__FechaRegistro = FechaRegistro
    def set__Estado(self, Estado):
        self.__Estado = Estado
    def set__Cliente(self, Cliente):
        self.__Cliente = Cliente
    
    def Registrar(self):
        """Registra el servicio cambiando su estado a Registrado."""
        self.__Estado = "Registrado"
        print(f"Servicio con ID {self.Id_servicio} ha sido registrado para el cliente {self.Cliente.Nombre} en la fecha {self.FechaRegistro}.")

    @abstractmethod 
    
    def Procesar(self): #metodo abstracto para procesar el servicio dependiendo el tipo solicitado 
        """
        Metodo abstracto que debe implementar cada subclase.
        Aplica polimorfismo: cada servicio procesa de forma distinta.
        """
        pass
    def Descripcion(self):
        print(f"ID del servicio: {self.__Id_servicio}")
        print(f"Fecha de registro: {self.__FechaRegistro}")
        print(f"Estado: {self.__Estado}")
        print(f"Cliente: {self.__cliente.get__Nombre()}")

#clase comprobante que forma parte de servicio de pago, tiene sus atributos y metodos (Relacion de composicion 1 a 1 con servicio de pago)
class Comprobante:
    """Clase que representa el comprobante de un pago.
    Tiene una relacion de composicion con ServicioPago:
    el comprobante se crea y destruye junto con el pago.
    """
    def __init__(self, Nro_comprobante, Monto_pagado, Tipo_comprobante, Fecha_emision):
        """
        Inicializa un comprobante de pago.
        Atributos:
            Nro_comprobante: numero unico del comprobante
            Monto_pagado: monto total pagado
            Tipo_comprobante: tipo de documento (recibo, factura, etc.)
            Fecha_emision: fecha en que se emitio el comprobante
        """
        self.__Nro_comprobante = Nro_comprobante
        self.__Monto_pagado = Monto_pagado
        self.__Tipo_comprobante = Tipo_comprobante
        self.__Fecha_emision = Fecha_emision

    """Retorna y establece los atributos mediante getters y setters."""
    def get__Nro_comprobante(self):
        return self.__Nro_comprobante
    def get__Monto_pagado(self):
        return self.__Monto_pagado
    def get__Tipo_comprobante(self):
        return self.__Tipo_comprobante
    def get__Fecha_emision(self):
        return self.__Fecha_emision
    def set__Nro_comprobante(self, Nro_comprobante):
        self.__Nro_comprobante = Nro_comprobante
    def set__Monto_pagado(self, Monto_pagado):
        self.__Monto_pagado = Monto_pagado
    def set__Tipo_comprobante(self, Tipo_comprobante):
        self.__Tipo_comprobante = Tipo_comprobante
    def set__Fecha_emision(self, Fecha_emision):
        self.__Fecha_emision = Fecha_emision
    
#metodos adicionales de la clase comprobante
    def Generar(self):
        """Genera el comprobante mostrando todos sus datos por pantalla."""
        print(f"Comprobante generado con número {self.__Nro_comprobante} por un monto de {self.__Monto_pagado} para el tipo de comprobante '{self.__Tipo_comprobante}' emitido el {self.__Fecha_emision}.")
        
    def Imprimir(self):
        """Imprime el detalle completo del comprobante."""
        print(f"Comprobante Nro: {self.__Nro_comprobante}")
        print(f"Monto pagado: {self.__Monto_pagado}")
        print(f"Tipo de comprobante: {self.__Tipo_comprobante}")
        print(f"Fecha de emisión: {self.__Fecha_emision}")
        
    def Anular(self):
        """Anula el comprobante emitido."""
        print(f"Comprobante con número {self.__Nro_comprobante} ha sido anulado.")


#clase servicio de pago, hereda de servicio de agua, implementa el metodo abstracto procesar
class ServicioPago(ServicioAgua):
    """ Clase que gestiona el pago del servicio de agua.
    Hereda de ServicioAgua e implementa el metodo abstracto procesar().
    Tiene una relacion de composicion con Comprobante.
    """
    def __init__(self, Id_servicio, FechaRegistro, Estado, Cliente, Nro_pago, Total,Metodo_pago, Fecha_vencimiento, Comprobante):
        """
        Inicializa un servicio de pago.
        Atributos:
            Id_servicio: identificador del servicio
            FechaRegistro: fecha de registro del pago
            Estado: estado del pago
            Cliente: cliente que realiza el pago
            Nro_pago: numero de pago
            Total: monto total a pagar
            Metodo_pago: metodo de pago (tarjeta, efectivo, etc.)
            Fecha_vencimiento: fecha limite de pago
            Comprobante: comprobante asociado al pago (inicia en None)
        """
        super().__init__(Id_servicio, FechaRegistro, Estado, Cliente)
        self.__Nro_pago = Nro_pago
        self.__Total = Total
        self.__Metodo_pago = Metodo_pago
        self.__Fecha_vencimiento = Fecha_vencimiento
        self.__Comprobante = Comprobante

    """Retorna y establece los atributos mediante getters y setters."""
    def get__Nro_pago(self):
        return self.__Nro_pago
    def get__Total(self):
        return self.__Total
    def get__Metodo_pago(self):
        return self.__Metodo_pago
    def get__Fecha_vencimiento(self):
        return self.__Fecha_vencimiento
    def get__Comprobante(self):
        return self.__Comprobante
    def set__Nro_pago(self, Nro_pago):
        self.__Nro_pago = Nro_pago
    def set__Total(self, Total):
        self.__Total = Total    
    def set__Metodo_pago(self, Metodo_pago):
        self.__Metodo_pago = Metodo_pago
    def set__Fecha_vencimiento(self, Fecha_vencimiento):
        self.__Fecha_vencimiento = Fecha_vencimiento
    def set__Comprobante(self, Comprobante):
        self.__Comprobante = Comprobante

    def VerificarPago(self):
        """Verifica si el pago ya fue procesado o no."""
        if self.Estado == "Procesado":
            print(f"El pago con ID de servicio {self.get__Id_servicio()} ya ha sido procesado.")
        else:
            print(f"El pago con ID de servicio {self.get__Id_servicio()} aún no ha sido procesado.")

    def GenerarComprobante(self, Nro_comprobante, Monto_pagado, Tipo_comprobante, Fecha_emision):
        """Genera el comprobante del pago (composicion).
        El comprobante se crea internamente y vive dentro del pago.
        Atributos:
            Nro_comprobante: numero del comprobante
            Monto_pagado: monto pagado
            Tipo_comprobante: tipo de comprobante
            Fecha_emision: fecha de emision
        """
        self.__Comprobante = Comprobante(Nro_comprobante, Monto_pagado, Tipo_comprobante, Fecha_emision)
        self.__Comprobante.Generar()

#uso del metodo abstracto procesar para el servicio de pago
    def Procesar(self):
        """Implementacion del metodo abstracto procesar() / polimorfismo.
        Verifica que el monto sea valido y genera el comprobante automaticamente.
        """
        if self.__Total > 0:
            self.set__Estado("Procesado") 
            print(f"Pago con ID de servicio {self.get__Id_servicio()} ha sido procesado para el cliente {self.get__Cliente().get__Nombre()}.")
            self.GenerarComprobante(f"C{self.__Nro_pago}", self.__Total, "Pago de servicio", self.get__FechaRegistro())
        else:
            print(f"El pago con ID de servicio {self.get__Id_servicio()} no puede ser procesado debido a que el monto total es inválido.")

#clase servicio de instalacion tiene 1 clase tecnico (agregracion 0 a mas),asi mismo esta clase tiene una relacion de Dependencia con las clases Nuevo y Reparacion, ya que estas clases dependen de servicio de instalacion para mostrar herencia multiple. 
class Tecnico:
    """Clase que representa a un tecnico del servicio de agua.
    Tiene una relacion de agregacion con ServicioInstalacion:
    el tecnico existe independientemente del servicio.
    """
    def __init__(self, Nombre_tecnico, Id_tecnico, Especialidad):
        """
        Inicializa un tecnico con sus datos.
        Atributos:
            Nombre_tecnico: nombre completo del tecnico
            Id_tecnico: identificador unico del tecnico
            Especialidad: area de especializacion del tecnico
        """
        self.__Nombre = Nombre_tecnico
        self.__Id_tecnico = Id_tecnico
        self.__Especialidad = Especialidad
    #getters y setters de la clase tecnico
    def get__Nombre(self):
        return self.__Nombre
    def get__Id_tecnico(self):
        return self.__Id_tecnico
    def get__Especialidad(self):
        return self.__Especialidad
    def set__Nombre(self, Nombre_tecnico):
        self.__Nombre = Nombre_tecnico
    def set__Id_tecnico(self, Id_tecnico):
        self.__Id_tecnico = Id_tecnico
    def set__Especialidad(self, Especialidad):
        self.__Especialidad = Especialidad
#metodos adicionales de la clase tecnico
    def AsignarTarea(self, servicio):
        """
        Asigna al tecnico a un servicio especifico.
        """
        print(f"Técnico {self.__Nombre} ha sido asignado al servicio con ID {servicio.get__Id_servicio()}.")  
    def RegistrarDisponibilidad(self, fecha, hora):
        """Registra la disponibilidad del tecnico para una fecha y hora.
        """
        print(f"Técnico {self.__Nombre} ha registrado su disponibilidad para el {fecha} a las {hora}.")

#clase servicio de instalacion, hereda de servicio de agua, implementa el metodo abstracto procesar
class ServicioInstalacion(ServicioAgua):
    """
    Clase que gestiona los servicios de instalacion de agua.
    Hereda de ServicioAgua e implementa el metodo abstracto procesar().
    Tiene una relacion de agregacion con la clase Tecnico.
    """
    def __init__(self, Id_servicio, FechaRegistro, Estado, Cliente, Tipo_instalacion, Monto_instalacion, Fecha_instalacion, Tecnicos):
        """
        Inicializa un servicio de instalacion.
        Atributos:
            Id_servicio: identificador del servicio
            FechaRegistro: fecha de registro
            Estado: estado del servicio
            Cliente: cliente asociado
            Tipo_instalacion: tipo de instalacion a realizar
            monto_instalacion: costo de la instalacion
            Fecha_instalacion: fecha programada para la instalacion
            Tecnicos: lista de tecnicos asignados al servicio
        """
        super().__init__(Id_servicio, FechaRegistro, Estado, Cliente)
        self.__Tipo_instalacion = Tipo_instalacion
        self.__Monto_instalacion = Monto_instalacion
        self.__Fecha_instalacion = Fecha_instalacion
        self.__Tecnicos = Tecnicos

    def get__Tipo_instalacion(self):
        return self.__Tipo_instalacion
    def get__Monto_instalacion(self):
        return self.__Monto_instalacion
    def get__Fecha_instalacion(self):
        return self.__Fecha_instalacion
    def get__Tecnicos(self):
        return self.__Tecnicos
    def set__Tipo_instalacion(self, Tipo_instalacion):
        self.__Tipo_instalacion = Tipo_instalacion
    def set__Monto_instalacion(self, Monto_instalacion):
        self.__Monto_instalacion = Monto_instalacion
    def set__Fecha_instalacion(self, Fecha_instalacion):
        self.__Fecha_instalacion = Fecha_instalacion
    def set__Tecnicos(self, Tecnicos):
        self.__Tecnicos = Tecnicos
#metodos adicionales de la clase servicio de instalacion
    def Procesar(self):
        """
        Implementacion del metodo abstracto procesar() — polimorfismo.
        Cambia el estado a Procesado y asigna los tecnicos al servicio.
        """
        self.set__Estado("Procesado")   # CORREGIDO: era self.Estado
        print(f"Servicio de instalación con ID {self.get__Id_servicio()} ha sido procesado para el cliente {self.get__Cliente().get__Nombre()}.")
        for tecnico in self.__Tecnicos:
            tecnico.AsignarTarea(self)
    
    def AsignarTecnico(self, tecnico):
        """
        Asigna un tecnico al servicio de instalacion.
        """
        self.__Tecnicos.append(tecnico)
        print(f"Técnico {tecnico.get__Nombre()} ha sido asignado al servicio de instalación con ID {self.get__Id_servicio()}.")

#clase nuevo hereda de clase instalación para mostrar herencia multiple
class Nuevo(ServicioInstalacion):
    """Clase que representa una nueva instalacion de agua.
    Hereda de ServicioInstalacion, agrega expediente y tipo de conexion.
    """
    def __init__(self, Id_servicio, FechaRegistro, Estado, Cliente, Tipo_instalacion, Monto_instalacion, Fecha_instalacion, Tecnicos, Nro_exp, Tipo_conexion):
        """
        Inicializa una nueva instalacion de agua.
        Atributos:
            Nro_exp: numero de expediente de la instalacion
            Tipo_conexion: tipo de conexion a instalar (domiciliaria, comercial, etc.)
            (los demas parametros se heredan de ServicioInstalacion)
        """
        super().__init__(Id_servicio, FechaRegistro, Estado, Cliente, Tipo_instalacion, Monto_instalacion, Fecha_instalacion, Tecnicos)
        self.__Nro_exp = Nro_exp
        self.__Tipo_conexion = Tipo_conexion
    def get__Nro_exp(self):
        return self.__Nro_exp
    def get__Tipo_conexion(self):
        return self.__Tipo_conexion
    def set__Nro_exp(self, Nro_exp):
        self.__Nro_exp = Nro_exp
    def set__Tipo_conexion(self, Tipo_conexion):
        self.__Tipo_conexion = Tipo_conexion
    
#metodos adicionales de la clase nuevo
    def Conectarred(self):
        """Establece la conexion de agua a la red del servicio."""
        print(f"Conexión de tipo {self.__Tipo_conexion} ha sido establecida para el servicio con ID {self.get__Id_servicio()}.")
    def Registrar_instalacion(self):
        """Registra la instalacion nueva con todos sus datos."""
        print(f"Instalación de tipo {self.get__Tipo_instalacion()} con número de expediente {self.__Nro_exp} ha sido registrada para el cliente {self.get__Cliente().get__Nombre()}.")

#clase reparacion, hereda de servicio de instalacion para mostrar herencia multiple
class Reparacion(ServicioInstalacion):
    """
    Clase que representa una orden de reparacion del servicio de agua.
    Hereda de ServicioInstalacion, agrega numero de orden y tipo de falla.
    """
    def __init__(self, Id_servicio, FechaRegistro, Estado, Cliente, Tipo_instalacion, Monto_instalacion, Fecha_instalacion, Tecnicos, Nro_orden, Falla):
        """
        Inicializa una reparacion del servicio de agua.
        Atributos:
            Nro_orden: numero de orden de reparacion
            Falla: descripcion de la falla a reparar
            (los demas parametros se heredan de ServicioInstalacion)
        """
        super().__init__(Id_servicio, FechaRegistro, Estado, Cliente, Tipo_instalacion, Monto_instalacion, Fecha_instalacion, Tecnicos)
        self.__Nro_orden = Nro_orden
        self.__Falla = Falla
    def get__Nro_orden(self):
        return self.__Nro_orden
    def get__Falla(self):
        return self.__Falla
    def set__Nro_orden(self, Nro_orden):
        self.__Nro_orden = Nro_orden
    def set__Falla(self, Falla):
        self.__Falla = Falla
    
    def Diagnostico(self):
        """Realiza el diagnostico de la falla reportada."""
        print(f"Diagnóstico de la falla '{self.__Falla}' para el servicio con ID {self.get__Id_servicio()} ha sido realizado.")
    def Repararservicio(self):
        """Completa la reparacion del servicio de agua."""
        print(f"Reparación del servicio con ID {self.get__Id_servicio()} ha sido completada para el cliente {self.get__Cliente().get__Nombre()}.")

#clase notificacion, tiene una relacion de dependencia y de agregacion de 1 a 1 con servicio de reclamo 
class Notificacion:
    """Clase que gestiona las notificaciones del servicio de reclamo.
    Tiene una relacion de agregacion con ServicioReclamo:
    la notificacion puede existir independientemente del reclamo.
    """
    def __init__(self, Id_notificacion, Fecha_notificacion, Medio_notificacion):
        """
        Inicializa una notificacion.
        Atributos:
            Id_notificacion: identificador unico de la notificacion
            Fecha_notificacion: fecha en que se envia la notificacion
            Medio_notificacion: medio por el que se notifica.
        """
        self.__Id_notificacion = Id_notificacion
        self.__Fecha_notificacion = Fecha_notificacion
        self.__Medio_notificacion = Medio_notificacion
    
    def get__Id_notificacion(self):
        return self.__Id_notificacion
    def get__Fecha_notificacion(self):
        return self.__Fecha_notificacion
    def get__Medio_notificacion(self):
        return self.__Medio_notificacion
    def set__Id_notificacion(self, Id_notificacion):
        self.__Id_notificacion = Id_notificacion
    def set__Fecha_notificacion(self, Fecha_notificacion):
        self.__Fecha_notificacion = Fecha_notificacion
    def set__Medio_notificacion(self, Medio_notificacion):
        self.__Medio_notificacion = Medio_notificacion
#metodos adicionales de la clase notificacion
    def Notificarreclamo(self, reclamo):
        """
        Envia una notificacion al cliente sobre su reclamo.
        """
        print(f"Notificación con ID {self.__Id_notificacion} ha sido enviada al cliente {reclamo.get__Cliente().get__Nombre()} por medio de {self.__Medio_notificacion} respecto al reclamo con ID {reclamo.get__Id_servicio()}.")
    def enviaremail(self, reclamo):
        """
        Envia un correo electronico al cliente sobre su reclamo.
        """
        print(f"Correo electrónico enviado al cliente {reclamo.get__Cliente().get__Nombre()} respecto al reclamo con ID {reclamo.get__Id_servicio()}.")
    
#clase servicio de reclamo, hereda de servicio de agua, implementa el metodo abstracto procesar
class ServicioReclamo(ServicioAgua):
    """
    Clase que gestiona los reclamos de los clientes.
    Hereda de ServicioAgua e implementa el metodo abstracto procesar().
    Tiene una relacion de agregacion con la clase Notificacion.
    """
    def __init__(self, Id_servicio, FechaRegistro, Estado, Cliente, Nro_reclamo,Tipo_reclamo, Motivo, Notificacion):
        """
        Inicializa un servicio de reclamo.
        Atributos:
            Id_servicio: identificador del servicio
            FechaRegistro: fecha de registro del reclamo
            Estado: estado del reclamo
            Cliente: cliente que realiza el reclamo
            Nro_reclamo: numero unico del reclamo
            Tipo_reclamo: tipo o categoria del reclamo
            Motivo: descripcion del motivo del reclamo
            Notificacion: objeto Notificacion asociado al reclamo
        """
        super().__init__(Id_servicio, FechaRegistro, Estado, Cliente)
        self.__Nro_reclamo = Nro_reclamo
        self.__Tipo_reclamo = Tipo_reclamo
        self.__Motivo = Motivo
        self.__Notificacion = Notificacion

    def get__Nro_reclamo(self):
        return self.__Nro_reclamo
    def get__Tipo_reclamo(self):
        return self.__Tipo_reclamo
    def get__Motivo(self):
        return self.__Motivo
    def get__Notificacion(self):
        return self.__Notificacion
    def set__Nro_reclamo(self, Nro_reclamo):
        self.__Nro_reclamo = Nro_reclamo
    def set__Tipo_reclamo(self, Tipo_reclamo):
        self.__Tipo_reclamo = Tipo_reclamo
    def set__Motivo(self, Motivo):
        self.__Motivo = Motivo
    def set__Notificacion(self, Notificacion):
        self.__Notificacion = Notificacion

    def Procesar(self):
        self.set__Estado("Procesado")   
        """procesar el reclamo cambiando su estado a Procesado y enviando una notificacion al cliente."""
        print(f"Servicio de reclamo con ID {self.get__Id_servicio()} ha sido procesado para el cliente {self.get__Cliente().get__Nombre()}.")
        if self.__Notificacion:
            self.__Notificacion.Notificarreclamo(self)
        else:
            print("No se ha generado una notificación para este reclamo.")

    def Atender(self):
        """Atiende el reclamo realizando las acciones necesarias para resolverlo."""
        print(f"Reclamo con ID {self.get__Id_servicio()} ha sido atendido para el cliente {self.get__Cliente().get__Nombre()}.")
    def Cerrar(self):
        """Completa el cierre del reclamo cambiando su estado a Cerrado."""
        self.set__Estado("Cerrado")
        print(f"Reclamo con ID {self.get__Id_servicio()} ha sido cerrado para el cliente {self.get__Cliente().get__Nombre()}.")

#instancias de las clases para mostrar su funcionamiento
#intancia para cliente

print("-----Datos del cliente-----")
cliente1 = Cliente("Carlos Ramirez", "C001", "carla@email.com", "av. lima 123")
print("Datos del cliente:")
cliente1.Registrardatos()

print("-----Datos del pago de servicio-----")
#intancia para pago de servicio
servicio_pago = ServicioPago("S001", "12/02/2026", "Registrado", cliente1, "P001", 100.0, "Tarjeta de crédito", "15/02/2026", None)
servicio_pago.Procesar()


print("-----Datos servicio de instalacion nueva-----")
#intancia para servicio de instalacion Nuevo
tecnico1 = Tecnico("Juan Medina", "T001", "instalador certificado")
servicio_instalacion_nuevo = Nuevo("S002", "30/02/2026", "Registrado", cliente1, "Instalación de nuevo servicio", 150.0, "05/03/2026", [tecnico1], "E001", "Conexión domiciliaria")
servicio_instalacion_nuevo.Registrar_instalacion()
servicio_instalacion_nuevo.Conectarred()


print("-----Datos de instalacion reparacion-----")
#intancia para servicio de instalacion Reparacion
tecnico2 = Tecnico("rodrigo caral", "T002", "Reparador certificado")
servicio_instalacion_reparacion = Reparacion("S003", "10/03/2026", "Registrado", cliente1, "Reparación de servicio", 80.0, "15/03/2026", [tecnico2], "O001", "Fuga de agua")
servicio_instalacion_reparacion.Procesar()
servicio_instalacion_reparacion.Diagnostico()
servicio_instalacion_reparacion.Repararservicio()


print("-----Datos de servicio reclamo-----")
#instancia para servicio de reclamo
notificacion1 = Notificacion("N001", "15/02/2026", "Correo electrónico")
servicio_reclamo = ServicioReclamo("S004", "20/02/2026", "Registrado", cliente1, "R001", "Reclamo por servicio interrumpido", "El servicio de agua ha estado interrumpido durante 3 días", notificacion1)
servicio_reclamo.Procesar()
servicio_reclamo.Atender()
servicio_reclamo.Cerrar()

