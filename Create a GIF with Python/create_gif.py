import imageio.v3 as iio

filenames = ['sakura_1.png', 'sakura_2.png']
images = []

for filename in filenames:
    images.append(iio.imread(filename))

iio.imwrite('sakura.gif', images, duration = 500, loop = 0)
