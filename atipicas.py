def plantilla_puerto():
    return (
        "*UTILIZACION DE PUERTO DE BAJA*\n"
        "TICKET:\nCLIENTE:\nDNI:\nCTO O CAJA NAP:\nPUERTO UTILIZADO:\nPOTENCIA DE PUERTO UTILIZADO:\nDNI DEL CLIENTE AFECTADO:\nCONTRATA:"
    )

def plantilla_splitter():
    return (
        "*SPLITTER (FOTO DE LA NAP/CTO CERRADA)*\n"
        "TICKET:\nCLIENTE COLOCADO EN SPLITTER:\nDNI DEL CLIENTE COLOCADO:\nDNI DEL CLIENTE AFECTADO:\nCTO:\nCOORDENADAS CTO:\nPUERTO UTILIZADO:\nPOTENCIA EN EL PUERTO SIN SPLITTER:\nPOTENCIA EN EL PUERTO CON SPLITTER:\nCONTRATA:"
    )
def plantilla_desconectado():
    return (
        "*ALERTA POR CLIENTE DESCONECTADO*\n"
        "TICKET:\nCLIENTE ATENDIDO:\nDNI DEL CLIENTE ATENDIDO:\nCTO O CAJA NAP:\nPUERTO:\nDNI DEL CLIENTE ACTUALMENTE CONECTADO EN EL PUERTO:\nDATOS DEL TECNICO QUE REPORTA:\nCONTRATA:"
    )
    
def plantilla_mesh():
    
    return (
        "*CAMBIO/ ENTREGA DE MESH*\n"
        "NOMBRE DEL CLIENTE:\nDNI:\nSN MESH NUEVO:\nMAC MESH NUEVO:\nSN MESH ACTUAL:(En caso de cambio de equipo)\nMAC MESH ACTUAL:(En caso de cambio de equipo)"
    )

def plantilla_telefono():
    return (
        "*CAMBIO / ENTREGA DE TELEFONO*\n"
        "NOMBRE DEL CLIENTE:\nDNI:\nMAC TELEFONO NUEVO:\nMAC TELEFONO ANTIGUO:(En caso de cambio de equipo)"
    )

def plantilla_winbox():
    return (
        "*CAMBIO / ENTREGA DE WINBOX*\n"
        "NOMBRE DEL CLIENTE:\nDNI:\nSN WINBOX NUEVO:\nMAC WINBOX NUEVO:\nSN WINBOX ANTIGUO:(En caso de cambio de equipo)\nMAC WINBOX ANTIGUO:(En caso de cambio de equipo)"
    )
