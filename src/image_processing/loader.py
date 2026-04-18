import cv2

def cargar_imagen(ruta: str):
    """Carga una imagen desde la ruta indicada."""
    imagen = cv2.imread(ruta)
    
    if imagen is None:
        print("Error: no se pudo cargar la imagen")
    
    return imagen