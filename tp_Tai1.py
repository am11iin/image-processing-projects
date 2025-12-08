import cv2
import numpy as np
import matplotlib.pyplot as plt

# --- 1. Chargement de l'image ---
img_gray = cv2.imread('lena.jpg', cv2.IMREAD_GRAYSCALE)  # image en niveaux de gris
img_color = cv2.imread('lena.jpg', cv2.IMREAD_COLOR)     # image en couleur (BGR)

# Vérification que l'image est bien chargée
if img_gray is None or img_color is None:
    print("Erreur : 'lena.jpg' introuvable")
    exit()

# Affichage OpenCV
cv2.imshow('Image Niveaux de Gris', img_gray)
cv2.imshow('Image Couleur', img_color)
cv2.waitKey(0)      # attend une touche
cv2.destroyAllWindows()  # ferme les fenêtres OpenCV

# Affiche la taille des images
print("Dimensions (gris) :", img_gray.shape)
print("Dimensions (couleur) :", img_color.shape)

# --- 2. Conversion BGR → RGB pour Matplotlib ---
img_rgb = cv2.cvtColor(img_color, cv2.COLOR_BGR2RGB)  # BGR -> RGB
plt.imshow(img_rgb)
plt.title("Image RGB")
plt.axis('off')  # supprime les axes
plt.show()

# --- 3. Séparation des canaux RGB ---
R, G, B = cv2.split(img_rgb)  # séparation en 3 canaux

plt.figure(figsize=(10, 4))
plt.subplot(1, 3, 1); plt.imshow(R, cmap='gray'); plt.title('Canal Rouge'); plt.axis('off')
plt.subplot(1, 3, 2); plt.imshow(G, cmap='gray'); plt.title('Canal Vert'); plt.axis('off')
plt.subplot(1, 3, 3); plt.imshow(B, cmap='gray'); plt.title('Canal Bleu'); plt.axis('off')
plt.show()

# --- 4. Conversion en gris ---
img_gray_cv = cv2.cvtColor(img_color, cv2.COLOR_BGR2GRAY)  # OpenCV
gray_formula = (0.299 * R + 0.587 * G + 0.114 * B).astype(np.uint8)  # Formule mathématique

plt.figure(figsize=(8, 4))
plt.subplot(1, 2, 1); plt.imshow(img_gray_cv, cmap='gray'); plt.title('Gris OpenCV'); plt.axis('off')
plt.subplot(1, 2, 2); plt.imshow(gray_formula, cmap='gray'); plt.title('Gris Formule'); plt.axis('off')
plt.show()

# --- 5. Sous-échantillonnage (réduction résolution) ---
img_echantillon = cv2.resize(img_gray, (50, 50), interpolation=cv2.INTER_NEAREST)
plt.imshow(img_echantillon, cmap='gray'); plt.title('Image 50x50'); plt.axis('off')
plt.show()

# --- 6. Quantification (réduction niveaux de gris) ---
def quantifier(img, K):
    step = 256 // K  # taille d'un intervalle
    quant_img = (img // step) * step + step // 2  # centre du niveau
    return quant_img.astype(np.uint8)

K_values = [2, 4, 8, 16, 32, 64]  # différents niveaux de quantification
plt.figure(figsize=(12, 6))
for i, K in enumerate(K_values):
    plt.subplot(2, 3, i + 1)
    img_quant = quantifier(img_gray, K)
    plt.imshow(img_quant, cmap='gray')
    plt.title(f'Quantification K={K}')
    plt.axis('off')
plt.show()
