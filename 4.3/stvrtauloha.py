from PIL import Image

pic = Image.open("3_pyramida.jpg")
pic2 = Image.new(mode="RGB", size=pic.size, color="white")
pixels = pic.load()
pixels2 = pic2.load()
for y in range(pic.size[1]):
    for x in range(pic.size[0]):
        pixels2[x, y] = pixels[x, y]
pic2.show()