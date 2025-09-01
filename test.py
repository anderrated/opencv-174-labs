import cv2
import sys
import numpy
import os

# # Read a colored PNG image
# image = cv2.imread('MyPic.jpg')

# if image is None:
#     print('Failed to read image from file')
#     sys.exit(1)

# # Convert image to grayscale

# # Split the channels
# b_channel = image[:, :, 0]
# g_channel = image[:, :, 1]
# r_channel = image[:, :, 2]

# grayscale = (0.299 * r_channel + 0.587 * g_channel + 0.114 * b_channel).astype(numpy.uint8)
# cv2.imwrite('out/Alpha.jpg', grayscale)

# # Display original and converted images
# cv2.imshow('MyPic.jpg', image)
# cv2.imshow('Alpha Gray Image', grayscale)

# # Average of RGB
# avg_grayscale = ((r_channel + g_channel + b_channel)/3).astype(numpy.uint8)
# cv2.imwrite('out/avg_Alpha.jpg', avg_grayscale)
# cv2.imshow('avg_Alpha.jpg', avg_grayscale)

# cv2.waitKey()
# cv2.destroyAllWindows()

# Camera Display
clicked = False
def onMouse(event, x, y, flags, param):
    global clicked
    if event == cv2.EVENT_LBUTTONUP:
        clicked = True

cameraCapture = cv2.VideoCapture(0)
cv2.namedWindow('Gwapa si Andrea')
cv2.setMouseCallback('Gwapa si Andrea', onMouse)

print('Showing camera feed. Click window or press any key to stop.')
success, frame = cameraCapture.read()
while success and cv2.waitKey(1) == -1 and not clicked:
    success, frame = cameraCapture.read()
    height, width = frame.shape[:2]
    row_height = height // 3
    col_width = width // 3

    # Change color of second and third horizontal lines (rows)
    frame[row_height:row_height+5, :] = [0, 255, 0]      # Second row line 
    frame[2*row_height:2*row_height+5, :] = [0, 255, 0]  # Third row line

    # Change color of second and third vertical lines (columns)
    frame[:, col_width:col_width+5] = [0, 255, 0]        # Second column line
    frame[:, 2*col_width:2*col_width+5] = [0, 255, 0]    # Third column line

    cv2.imshow('MyWindow', frame)
    success, frame = cameraCapture.read()

cv2.destroyWindow('MyWindow')
