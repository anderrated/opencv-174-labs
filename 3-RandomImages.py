import cv2
import numpy
import os

# Make an array of 360,000 random bytes.
randomByteArray = bytearray(os.urandom(360000))
flatNumpyArray = numpy.array(randomByteArray)

# Convert the array to make a 600x600 grayscale image.
grayImage = flatNumpyArray.reshape(600, 600)
cv2.imwrite('out/RandomGray.png', grayImage)
cv2.imshow('Random Gray Image', grayImage)


# Convert the array to make a 400x300 (h, w) color image.
bgrImage = flatNumpyArray.reshape(400, 300, 3)
cv2.imwrite('out/RandomColor.png', bgrImage)


#???
bgrImage[150:160,150:160]=(255,255,255)
cv2.imshow('Random Color  Image', bgrImage)



# Split the channels
b_channel = bgrImage[:, :, 0]
g_channel = bgrImage[:, :, 1]
r_channel = bgrImage[:, :, 2]

# Print the matrices
numpy.set_printoptions(threshold=100, linewidth=150)  # Adjust to control matrix print size

print("Red Channel Matrix:\n", r_channel)
print("\nGreen Channel Matrix:\n", g_channel)
print("\nBlue Channel Matrix:\n", b_channel)


cv2.waitKey()
cv2.destroyAllWindows()


