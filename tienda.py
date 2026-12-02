from collections.abc import Sequence


def calcular_descuento(precio:float,porcentaje:float):
    """Calcula el precio final tras aplicar un descuento.

    Args:
        precio: Precio original del producto, en euros
        porcentaje: Descuento

    Return:
        Precio con el descuento aplicado

    Raises
        ValueError: Porcentaje fuera de rango

    Example:
        >>>calcular_descuento(100.0,20)
         80.0
    """
    if not 0 <= porcentaje <=100:
        raise ValueError("El porcentaje debe estar entre 0 y 100")
    return precio * (1-porcentaje/100)

def calcular_total(precios:Sequence[float],iva: float = 21.0)-> float:
    """Calcula el total de una compra con IVA.
    
        Args:
            precio: Precio de cada producto sin IVA
            porcentaje: 21%
    
        Return:
            Precio de la compra con IVA
        
        Example:
            >>>calcular_total(10.0,20.0)
             36.3
        """
    return round(sum(precios)*(1+iva/100),2)

