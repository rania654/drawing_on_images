import cv2


img = cv2.imread("bilateral.jpg")

# Drawing a line
start_point = (40,40)
end_point = (350,350)
bgr = (200,0,200)
thickness = 8

img = cv2.line(img, start_point, end_point, bgr, thickness)
cv2.imshow("Scenery", img)
cv2.waitKey(0)


# Drwaing a rectangle
tl = (40,200)
br = (200,40)
colour = (210,0,200)
thickness = 5
img = cv2.rectangle(img, tl, br, colour, thickness)
cv2.imshow("Scenery", img)
cv2.waitKey(0)


# # Drawing a circle
# coor = (200,300)
# radius = 30
# colour = (200,0,100)
# thickness = 8
# img = cv2.circle(img,coor,radius,colour,thickness)
# cv2.imshow("Scenery", img)
# cv2.waitKey(0)

# Creating filled rectangle
img = cv2.rectangle(img, (60,180), (180,60), (210,0,100),-1)
cv2.imshow("Scenery", img)
cv2.waitKey(0)

img = cv2.circle(img,(90,80),10,(100,0,200),-1)
cv2.imshow("Scenery", img)
cv2.waitKey(0)

img = cv2.circle(img,(90,90),10,(100,0,200),-1)
cv2.imshow("Scenery", img)
cv2.waitKey(0)

img = cv2.circle(img,(110,100),10,(100,0,200),-1)
cv2.imshow("Scenery", img)
cv2.waitKey(0)

img = cv2.circle(img,(130,110),10,(100,0,200),-1)
cv2.imshow("Scenery", img)


cv2.waitKey(0)
cv2.destroyAllWindows()