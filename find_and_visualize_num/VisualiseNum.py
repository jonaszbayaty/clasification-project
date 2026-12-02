import matplotlib.pyplot as plt




def visualize_num(row):
    image = row.reshape(28, 28)
    genImg = plt.imshow(image, cmap='gray')
    plt.axis('off')
    plt.show()
    return genImg