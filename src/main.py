import urllib.request
import cv2
import numpy as np
import matplotlib.pyplot as plt

image_url = "https://picsum.photos/400/400"

request = urllib.request.Request(image_url)
with urllib.request.urlopen(request) as response:
    image_data = response.read()

byte_array = np.asarray(bytearray(image_data), dtype=np.uint8)
image_bgr = cv2.imdecode(byte_array, cv2.IMREAD_COLOR)

image_rgb = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2RGB)
image_gray = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2GRAY)

plt.figure(figsize=(5, 5))
plt.imshow(image_rgb)
plt.axis("off")
plt.show()

gray_hist = cv2.calcHist([image_gray], [0], None, [256], [0, 256])

plt.plot(gray_hist, color="black")
plt.title("histogram jasnosci")
plt.xlabel("wartosc jasnosci")
plt.ylabel("liczba pikseli")
plt.show()

bgr_channels = cv2.split(image_bgr)
channel_colors = ["blue", "green", "red"]

plt.figure(figsize=(10, 4))
for idx in range(3):
    channel_hist = cv2.calcHist([bgr_channels[idx]], [0], None, [256], [0, 256])
    plt.plot(channel_hist, color=channel_colors[idx])

plt.title("histogramy kanalow rgb")
plt.xlabel("wartosc koloru")
plt.ylabel("liczba pikseli")
plt.show()

low_clip_ratio = np.sum(image_gray < 15) / image_gray.size
high_clip_ratio = np.sum(image_gray > 240) / image_gray.size

p10 = np.percentile(image_gray, 10)
p90 = np.percentile(image_gray, 90)
contrast_percentile = p90 - p10

mean_deviation = np.mean(np.abs(image_gray - np.mean(image_gray)))

hist_norm = gray_hist / np.sum(gray_hist)
image_entropy = -np.sum(hist_norm * np.log2(hist_norm + 1e-7))

print(f"udzial bardzo ciemnych pikseli: {low_clip_ratio:.2f}")
print(f"udzial bardzo jasnych pikseli: {high_clip_ratio:.2f}")
print(f"kontrast percentylowy: {contrast_percentile:.2f}")
print(f"srednie odchylenie jasnosci: {mean_deviation:.2f}")
print(f"entropia histogramu: {image_entropy:.2f}")

if low_clip_ratio > 0.2 or high_clip_ratio > 0.2:
    print("jakosc niska - utrata detali przez clipping")
elif contrast_percentile < 60:
    print("jakosc niska - mala rozpietosc tonalna")
elif mean_deviation < 35:
    print("jakosc srednia - obraz plaski")
elif image_entropy < 6.2:
    print("jakosc srednia - malo szczegolow")
else:
    print("jakosc dobra")

#bonus
equalized_gray = cv2.equalizeHist(image_gray)

plt.figure(figsize=(5,5))
plt.imshow(equalized_gray, cmap="gray")
plt.title("obraz po wyrownaniu histogramu")
plt.axis("off")
plt.show()

equalized_hist = cv2.calcHist([equalized_gray], [0], None, [256], [0,256])

plt.plot(equalized_hist, color="black")
plt.title("histogram po poprawie jakosci")
plt.xlabel("wartosc jasnosci")
plt.ylabel("liczba pikseli")
plt.show()
