"""Sistema de nómina solicitado en la Actividad Integradora de Programación I."""


PORCENTAJE_IESS = 0.0945
HORAS_MENSUALES = 240
RECARGO_HORA_EXTRA = 1.5
MAXIMO_HORAS_EXTRA = 60


def validar_cedula(cedula):
    """Devuelve True cuando la cédula ecuatoriana cumple todas las reglas."""
    if len(cedula) != 10 or not cedula.isdigit():
        return False

    provincia = int(cedula[0:2])
    if not (1 <= provincia <= 24 or provincia == 30):
        return False

    if int(cedula[2]) >= 6:
        return False

    coeficientes = [2, 1, 2, 1, 2, 1, 2, 1, 2]
    suma = 0

    for posicion in range(9):
        producto = int(cedula[posicion]) * coeficientes[posicion]
        if producto > 9:
            producto -= 9
        suma += producto

    residuo = suma % 10
    digito_verificador = 0 if residuo == 0 else 10 - residuo
    return digito_verificador == int(cedula[9])


def solicitar_texto(mensaje):
    """Solicita un texto y evita que el usuario deje el dato vacío."""
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("Error: este dato no puede quedar vacío.")


def solicitar_cedula():
    """Solicita la cédula hasta recibir una que sea válida."""
    while True:
        cedula = input("Número de cédula: ").strip()
        if validar_cedula(cedula):
            return cedula
        print("Error: la cédula ingresada no es válida. Intente nuevamente.")


def solicitar_decimal(mensaje, minimo=0, maximo=None, permitir_minimo=True):
    """Solicita un decimal y controla errores y límites permitidos."""
    while True:
        try:
            texto = input(mensaje).strip().replace(",", ".")
            valor = float(texto)

            cumple_minimo = valor >= minimo if permitir_minimo else valor > minimo
            if not cumple_minimo:
                comparacion = "mayor o igual" if permitir_minimo else "mayor"
                print(f"Error: el valor debe ser {comparacion} que {minimo:.2f}.")
                continue

            if maximo is not None and valor > maximo:
                print(f"Error: el valor no puede superar {maximo:.2f}.")
                continue

            return valor
        except ValueError:
            print("Error: ingrese un número válido, por ejemplo 550.00.")


def solicitar_entero_rango(mensaje, minimo, maximo):
    """Solicita un entero dentro de un rango y controla ValueError."""
    while True:
        try:
            valor = int(input(mensaje).strip())
            if minimo <= valor <= maximo:
                return valor
            print(f"Error: ingrese un número entero entre {minimo} y {maximo}.")
        except ValueError:
            print("Error: ingrese un número entero válido.")


def clasificar_sueldo_neto(sueldo_neto):
    """Clasifica el sueldo neto en rango bajo, medio o alto."""
    if sueldo_neto < 500:
        return "Bajo"
    if sueldo_neto <= 1000:
        return "Medio"
    return "Alto"


def calcular_nomina(sueldo_base, horas_extra, bono, anticipos):
    """Realiza los seis cálculos obligatorios y devuelve sus resultados."""
    if sueldo_base <= 0:
        raise ValueError("El sueldo base debe ser mayor que cero.")
    if horas_extra < 0 or horas_extra > MAXIMO_HORAS_EXTRA:
        raise ValueError("Las horas extra deben estar entre 0 y 60.")
    if bono < 0:
        raise ValueError("El bono no puede ser negativo.")
    if anticipos < 0:
        raise ValueError("Los anticipos no pueden ser negativos.")

    valor_hora = sueldo_base / HORAS_MENSUALES
    pago_horas_extra = horas_extra * valor_hora * RECARGO_HORA_EXTRA
    total_ingresos = sueldo_base + pago_horas_extra + bono

    if anticipos > total_ingresos:
        raise ValueError("Los anticipos no pueden superar el total de ingresos.")

    aporte_iess = total_ingresos * PORCENTAJE_IESS
    total_descuentos = aporte_iess + anticipos
    sueldo_neto = total_ingresos - total_descuentos

    return {
        "valor_hora": valor_hora,
        "pago_horas_extra": pago_horas_extra,
        "total_ingresos": total_ingresos,
        "aporte_iess": aporte_iess,
        "total_descuentos": total_descuentos,
        "sueldo_neto": sueldo_neto,
        "rango": clasificar_sueldo_neto(sueldo_neto),
    }


def mostrar_recibo(nombre, cedula, cargo, sueldo_base, horas_extra, bono, anticipos, resultados):
    """Muestra el recibo final de forma ordenada y con dos decimales."""
    print("\n" + "=" * 58)
    print("                 RECIBO MENSUAL DE NÓMINA")
    print("=" * 58)
    print(f"Empleado: {nombre}")
    print(f"Cédula:   {cedula}")
    print(f"Cargo:    {cargo}")
    print("-" * 58)
    print("INGRESOS")
    print(f"Sueldo base:                    $ {sueldo_base:10.2f}")
    print(f"Horas extra ({horas_extra:2d}):              $ {resultados['pago_horas_extra']:10.2f}")
    print(f"Bono adicional:                 $ {bono:10.2f}")
    print(f"Total de ingresos:              $ {resultados['total_ingresos']:10.2f}")
    print("-" * 58)
    print("DESCUENTOS")
    print(f"Aporte personal al IESS (9,45 %): $ {resultados['aporte_iess']:8.2f}")
    print(f"Anticipos o préstamos:            $ {anticipos:8.2f}")
    print(f"Total de descuentos:              $ {resultados['total_descuentos']:8.2f}")
    print("=" * 58)
    print(f"SUELDO NETO:                       $ {resultados['sueldo_neto']:8.2f}")
    print(f"Rango salarial: {resultados['rango']}")
    print("=" * 58)


def main():
    """Coordina el ingreso de datos, los cálculos y la salida del programa."""
    print("=" * 58)
    print("              SISTEMA DE NÓMINA EN PYTHON")
    print("=" * 58)

    nombre = solicitar_texto("Nombre del empleado: ")
    cedula = solicitar_cedula()
    cargo = solicitar_texto("Cargo: ")
    sueldo_base = solicitar_decimal(
        "Sueldo base mensual (USD): ", minimo=0, permitir_minimo=False
    )
    horas_extra = solicitar_entero_rango(
        "Horas extra trabajadas (0 a 60): ", 0, MAXIMO_HORAS_EXTRA
    )
    bono = solicitar_decimal("Bono adicional (USD, puede ser 0): ", minimo=0)

    # Se calcula primero el ingreso para conocer el máximo anticipo permitido.
    calculo_preliminar = calcular_nomina(sueldo_base, horas_extra, bono, 0)
    anticipos = solicitar_decimal(
        "Anticipos o préstamos (USD): ",
        minimo=0,
        maximo=calculo_preliminar["total_ingresos"],
    )

    resultados = calcular_nomina(sueldo_base, horas_extra, bono, anticipos)
    mostrar_recibo(
        nombre,
        cedula,
        cargo,
        sueldo_base,
        horas_extra,
        bono,
        anticipos,
        resultados,
    )

    input("\nPresione Enter para finalizar...")


if __name__ == "__main__":
    main()
