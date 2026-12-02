# EJERCICIO: documentar código Python
#
# Tareas:
#   1. Añade type hints a todas las funciones y métodos.
#   2. Escribe un docstring estilo Google en el módulo, en cada función,
#      en cada clase y en cada método público.
#   3. Incluye una sección Example con doctest en al menos 3 funciones/métodos.
#   4. Comprueba tu trabajo:
#        - Pasa el ratón sobre una función en VS Code.
#        - python -c "import ejercicio; help(ejercicio.Alumno)"
#        - python -m doctest -v ejercicio.py


def calcular_media(notas):
    """Calcula la media de las notas
    
        Args:
            Notas: Notas almacenadas
    
        Return:
            La nota media de las notas
    
        Raises
            ValueError: Lista vacia
    
        Example:
            >>> calcular_media(notas)
             nota 1 = 10
             nota 2 = 0
             media = 5
        """
    
    if not notas:
        raise ValueError("La lista de notas no puede estar vacía")
    return round(sum(notas) / len(notas), 2)


def es_aprobado(nota, minimo=5.0):
    """Calcula si la nota es aprobado
        
            Args:
                Nota: Puntuacion
                minimo= El aprobado es un 5
        
            Return:
                La nota es mayor o igual al minimo

            Example:
                >>> es_aprobado(6,minimo)
                6
            """
    return nota >= minimo


def clasificar_nota(nota):
    """Clasificar la nota 
        
            Args:
                Nota: Puntuacion
        
            Return:
                La clasificacion de las notas
        
            Raises
                ValueError: La nota tiene que estar entre 0 y 10
        
            Example:
                >>>clasificar(nota)
                nota = 5
                return "Aprobado"
            """
    
    if not 0 <= nota <= 10:
        raise ValueError("La nota debe estar entre 0 y 10")
    if nota < 5:
        return "Suspenso"
    if nota < 7:
        return "Aprobado"
    if nota < 9:
        return "Notable"
    return "Sobresaliente"


class Alumno:
    """Representa un alumno
            
                Args:
                    Nombre: Nombre del alumno
                    Notas: Puntuacion de sus notas

                 Example:
                    >>> Alumno(Ruben,notas)
                """
    def __init__(self, nombre, notas=None):
        """Crea un alumno alumno
                
                    Args:
                        Nombre: Nombre del alumno
                        notas: 0 notas 
                
                    Return:
                        La clasificacion de las notas
                
                    Example:
                        >>> def__init__(self,Ruben,notas)
                    """
        self.nombre = nombre
        self.notas = notas if notas is not None else []

    def agregar_nota(self, nota):
        """Agregar nota
                
                    Args:
                        Nota: Puntuacion
                
                    Return:
                        Agrega la nota a su lista de notas
                
                    Raises
                        ValueError: La nota tiene que estar entre 0 y 10
                
                    Example:
                        >>> agregar_nota(self,nota)
                        nota = 5
                    """
        if not 0 <= nota <= 10:
            raise ValueError("La nota debe estar entre 0 y 10")
        self.notas.append(nota)

    def media(self):
        """Calcular la media
                
                    Return:
                        El metodo para calcular la media
       
                    Example:
                        >>> media(self)
                        calcular_media(notas)
                    """
        return calcular_media(self.notas)

    def esta_aprobado(self):
        """Calcular si esta aprobado o no
                        
            Return:
                 El metodo para calcular la media
               
            Example:
                >>> media(self)
                    calcular_media(notas)
         """
        return es_aprobado(self.media())


class Aula:
    """Crea un aula
                
        Args:
            Nombre: Nombre del aula
    
        Example:
            >>> Aula(A-33)
    """
    def __init__(self, nombre):
        """Representa un alumno
                    
            Args:
                Nombre: Nombre del aula
                Alumno: Inicializa una lista de alumnos vacia
        
            Example:
                >>> Aula(A-33)
        """
        self.nombre = nombre
        self.alumnos = []

    def matricular(self, alumno):
        """Matricular un alumno en el aula                 
                    Args:
                        Alumno: Nombre del alumno
                
                    Example:
                        >>> matricular(Ruben)
                """
        self.alumnos.append(alumno)

    def buscar_alumno(self, nombre):
        """Buscar un alumno en el aula 
                        
            Args:
                Nombre: Nombre del alumno que queremos buscar
                        
            Return:
                Devuelve el alumno si es encontrado o no
                        
            Example:
                >>> buscar_alumno(self,nombre)
                    Encontrado o no
        """

        for alumno in self.alumnos:
            if alumno.nombre.lower() == nombre.lower():
                return alumno
        return None

    def mejor_alumno(self):
        if not self.alumnos:
            return None
        return max(self.alumnos, key=lambda alumno: alumno.media())