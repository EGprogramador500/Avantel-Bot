def plantilla_llegada():
    return (
        "*PLANTILLA DE LLEGADA (REITERADAS/GARANTIAS)*\n"
        "TICKET:\nDNI:\nCLIENTE:\nDIRECCION:\nCONTRATA:\nCUADRILLA:\nOBS: LLEGADA AL DOMICILIO DEL CLIENTE"
    )

def plantilla_recableado():
    return (
        "*AUTORIZACION PARA RECABLEADO MISMA CTO/CAMBIO DE CTO- CAJA NAP /TRASLADO*\n"
        "TICKET:\nCLIENTE:\nDNI:\nCTO O CAJA NAP:\nDIRECCION O NOMBRE DE EDIFICIO:\nNUMERO DE PUERTO:\nPOTENCIA DE PUERTO:\nMETRAJE UTILIZADO:\nNOMBRE DEL TECNICO:\nGESTION A REALIZAR:(Especificar: Recableado CTO original / Cambio de CTO / Traslado / Reubicación) "
    )

def plantilla_costo():
    return (
        "*PLANTILLA PARA VALIDAR COSTO O CAMBIO DE TICKET*\n"
        "NOMBRE DEL CLIENTE(A):\nDNI:\nTELEFONO:\nDIRECCION DEL SERVICIO:\nSOLICITUD O DAÑO DETECTADO:\nOBS:"
    )

def plantilla_pext():
    return (
        "*PLANTILLA DE REPORTE PEXT*\n"
        "Ticket:\nNombre del cliente:\nDNI:\nDistrito:\nCoordenadas de la CTO:\nCTO:\nNombre y apellido del tec:\nContrata:\nNúmero de puertos degradado:\nObs:\n\nEn caso de ser condominio:\nNombre del condominio\nPiso donde se ubica la caja nap\n\nFotos para presentar PEXT:\nFoto de la CTO rotulada cerrada\nFoto de la CTO rotulada abierta\n3 fotos de los puertos degradados"
    )

def plantilla_finalizacion():
    return (
        "*PLANTILLA FINALIZACION (REITERADAS / GARANTIAS)   *\n"
        "Ticket:\nNombre del cliente:\nDNI:\nTrabajo realizado:\nAdjuntar resumen de consultas(BOT)"
    )
