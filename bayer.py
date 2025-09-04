from PIL import Image

image = Image.open("./frog.jpg")
raster = image.load()

for x in range(image.width):
    for y in range(image.height):
        pixel = raster[x,y]
        
        r, g, b = pixel
        
        k = 0
        
        # Simpler version
        if x % 2 != y % 2:
            k = g
        else:
            if x%2 == 0:
                k = r
            else:
                k = b
        
        # The high-level concept
        # if y %2 == 0:
        #     #Works if I'm on an even row
        #     if(x % 2 == 0): #Is x even?
        #         k = r
        #     else:
        #         k = g
        # else:
        #     # I'm on an odd row
        #     if x % 2 == 0:
        #         k = g
        #     else:
        #         k = b
        
        raster[x,y] = (k, k, k)
        
imageRGB = Image.new("RGB", (image.width, image.height))
rasterRGB = imageRGB.load()        
# Create RGB Bayer Filter image
for x in range(image.width):
    for y in range(image.height):
        pixel = raster[x,y]
        
        k = pixel[0]
        
        out = (k, 0, 0)
        if x % 2 != y % 2:
            out = (0, k, 0)
        else:
            if x%2 == 0:
                out = (k, 0, 0)
            else:
                out = (0, 0, k)
        
        rasterRGB[x,y] = out
imageRGB.save("./frog_bayer_RGB.png")

imageSmall = Image.new("RGB", (image.width//2, image.height//2))
rasterSmall = imageSmall.load()

for x in range(imageSmall.width):
    for y in range(imageSmall.height):
        upperLeft = (x*2, y*2)
        
        redPixel = rasterRGB[upperLeft[0], upperLeft[1]]
        greenPixel1 = rasterRGB[upperLeft[0]+1, upperLeft[1]]
        greenPixel2 = rasterRGB[upperLeft[0], upperLeft[1]+1]
        bluePixel = rasterRGB[upperLeft[0]+1, upperLeft[1]+1]
        
        
        rasterSmall[x,y] = (redPixel[0],(greenPixel1[1]+greenPixel2[1])//2 , bluePixel[2])
imageSmall.save("./frog_bayer_small.png")


image.save("./frog_bayer.png")
        
        
