#INPUTS
image_modality = input("type image modality: ")
image_width = int(input("type image width:: "))
image_height = int(input("type image height: "))
number_slices = int(input("type number of slices: "))
pixel_spacing_mm = float(input("type pixel spacing: "))
slice_thickness_mm = float(input("type slice thickness: "))
bits_allocated_voxel = int(input("type Bits allocated per voxel: "))

if image_width <= 0 or image_height <= 0 or number_slices <= 0 or pixel_spacing_mm <= 0 or slice_thickness_mm <= 0 or bits_allocated_voxel <= 0:
    print("Error Invalid dataset parameters.")
else:
    print("Valid parameters")
    total_voxel = image_width * image_height * number_slices
    phyisical_image_width_mm = image_width * pixel_spacing_mm
    phyisical_image_height_mm = image_height * pixel_spacing_mm 
    voxel_volume_mm3 = (pixel_spacing_mm ** 2) * slice_thickness_mm
    datasize_mib = total_voxel * (bits_allocated_voxel/8) / (1024**2)
    if voxel_volume_mm3 <= 1:
        print("High resolution")
    elif voxel_volume_mm3 <= 5:
        print("Medium resolution")
    else:
        print("Low resolution") 
    if datasize_mib <= 50:
        print("small dataset")
    elif datasize_mib <= 200:
        print("Medium dataset")
    else:
        print("Large dataset") 
    if (not image_modality== "CT" or image_modality== "MRI"):
        print("Worning: wrong modality")
    if image_width != image_height:
        print("Worning: image is not a square")
    if slice_thickness_mm > 3:
        print("Slice thickness exceeds 3 mm")        


    print("\n REPORT=================\n")

    print(f"total voxel: {total_voxel}")
    print(f"phyisical image width: {phyisical_image_width_mm}mm")
    print(f"phyisical image height: {phyisical_image_height_mm}mm")
    print(f"voxel volume: {voxel_volume_mm3:.2f}mm³")
    print(f"dataset size: {datasize_mib}MiB")


    print("\n=====================\n")
