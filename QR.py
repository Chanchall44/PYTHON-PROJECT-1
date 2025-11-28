import qrcode
import matplotlib.pyplot as plt
import matplotlib.image as mpimg


def make_qr_code():
    my_data = input("Enter the data you want to encode in the QR code: ")
    print(f"Data to encode: {my_data}")
    qr_image = qrcode.make(my_data)
    file_name = "my_qr_code.png"
    qr_image.save(file_name)
    print("Displaying the generated QR Code:")

    img_to_display = mpimg.imread(file_name)

    plt.figure(figsize=(5, 5))
    plt.imshow(img_to_display, cmap='gray')
    plt.axis('off')
    plt.title("chanchal's QR")
    plt.show()
    print("\nProject Done!!!!!")

make_qr_code()
