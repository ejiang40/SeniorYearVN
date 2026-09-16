
image bg city_street4_ni= "bgs/city_street4_ni.jpg"


define crowdtrans = Dissolve(0.3)
transform crowdgen(img1, img2, img3):
    img1
    block:
        1.0
        img2 with crowdtrans
        1.0
        img3 with crowdtrans
        1.0
        img1 with crowdtrans
        repeat


