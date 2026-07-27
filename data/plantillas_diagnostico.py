"""
===============================================================================
SDNU

Plantillas de Diagnóstico

Descripción:
Contiene las plantillas oficiales utilizadas para elaborar
los dictámenes de no utilidad.

Todas las plantillas pueden editarse conforme cambie
el criterio de la Subdirección.
===============================================================================
"""

PLANTILLAS = {

    "Obsolescencia Tecnológica":
"""
Derivado de la revisión técnica realizada al equipo, se determinó
que sus características tecnológicas han sido rebasadas por los
requerimientos actuales de operación, por lo que el equipo ya no
cumple con las necesidades institucionales y resulta procedente
su baja.
""",

    "Daño en Tarjeta Madre":
"""
Derivado de la revisión técnica realizada al equipo, se detectó
daño en la tarjeta madre, componente indispensable para su
funcionamiento.

Considerando la antigüedad del equipo, la disponibilidad de
refacciones y el costo de reparación, se determina que la
reparación no resulta técnica ni económicamente viable,
por lo que se considera procedente su baja.
""",

    "Daño en Disco Duro":
"""
Durante la revisión técnica se detectó daño en la unidad de
almacenamiento (disco duro), impidiendo el funcionamiento
adecuado del equipo.

Debido al estado general del equipo y al costo de reparación,
se determina que no resulta viable efectuar su reparación.
""",

    "Daño en Fuente de Poder":
"""
Se detectó daño en la fuente de alimentación del equipo,
impidiendo su correcto funcionamiento.

Considerando la antigüedad del equipo y el costo que implica
su reparación, se concluye que no resulta conveniente su
rehabilitación.
""",

    "Equipo Incompleto":
"""
Durante la inspección física se constató que el equipo no cuenta
con todos los componentes necesarios para su funcionamiento,
por lo que no es posible su rehabilitación.
""",

    "Sin Soporte del Fabricante":
"""
Se verificó que el fabricante ha descontinuado el soporte técnico
y el suministro de refacciones para el equipo, por lo que no es
posible garantizar su funcionamiento futuro.
""",

    "Otro":
""
}