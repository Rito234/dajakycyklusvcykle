from PIL import Image

pic = Image.open("3_pyramida.jpg")
pixels = pic.load()
for y in range(pic.size[1]):
    for x in range(pic.size[0]):
        temp = pixels[x, y]
        seda = sum(temp) // 3
        if seda < 128:
            seda = 0
        else:
            seda = 255
        pixels[x, y] = (seda, seda, seda)
pic.show()