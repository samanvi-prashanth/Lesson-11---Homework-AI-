import cv2
def apply_color_filter(image, filter) :
    f_image = image.copy()
    if filter == 'original' :
        return f_image
    elif filter == 'yellow_tint' :
        f_image[:, :, 0] = 0
    elif filter == 'purple_tint' :
        f_image[:, :, 1] = 0
    elif filter == 'cyan_tint' :
        f_image[:, :, 2] = 0
    elif filter == 'red_tint' :
        f_image[:, :, 0] = 0
        f_image[:, :, 1] = 0
    elif filter == 'blue_tint' :
        f_image[:, :, 1] = 0
        f_image[:, :, 2] = 0
    elif filter == 'green_tint' :
        f_image[:, :, 0] = 0
        f_image[:, :, 2] = 0
    elif filter == 'increase_red' :
        f_image[:, :, 2] = cv2.add(f_image[:, :, 2], 50)    
    elif filter == 'decrease_blue' :
        f_image[:, :, 0] = cv2.subtract(f_image[:, :, 0], 60)
    return f_image
image = cv2.imread('Kannada 3.jpg')
if image is None :
    print('Error! Image not found')
else :
    image = cv2.resize(image, (600, 400))
    filter = 'original'
    print('Press the keys to apply filters')
    print("o - Original\nb - Blue tint\nr - Red tint\ng - Green tint\np - Purple tint\nc - Cyan tint\ny - Yellow tint\nd - Decrease blue intensity\ni - Increase red intensity\ns - Save\nq - Quit program")
    while True :
        f_image = apply_color_filter(image, filter)
        cv2.imshow('Filtered image', f_image)
        key = cv2.waitKey(0) & 0xFF
        if key == ord('o') :
            filter = 'original'
        elif key == ord('b') :
            filter = 'blue_tint'
        elif key == ord('r'):
            filter = 'red_tint'
        elif key == ord('p') :
            filter = 'purple_tint'
        elif key == ord('y') :
            filter = 'yellow_tint'        
        elif key == ord('c') :
            filter = 'cyan_tint'
        elif key == ord('g') :
            filter = 'green_tint'
        elif key == ord('d') :
            filter = 'decrease_blue'
        elif key == ord('i') :
            filter = 'increase_red'
        elif key == ord('s') :
            cv2.imwrite(f'{filter}_image.jpg', f_image)
            print(f"Image saved as {filter}_image.jpg")
        elif key == ord('q') :
            print('Exiting ..')
            break
        else :
            print('Invalid input!')
    cv2.destroyAllWindows()
