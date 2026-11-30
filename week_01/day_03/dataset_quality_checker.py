image_modality = input("type image modality: ")
image_width = int(input("type image width:: "))
image_height = int(input("type image height: "))
number_slices = int(input("type number of slices: "))
pixel_spacing_mm = float(input("type pixel spacing: "))
slice_thickness_mm = float(input("type slice thickness: "))
bits_allocated_voxel = int(input("type Bits allocated per voxel: "))
available_memory_mib = float(input("type Available memory: "))

if image_width <= 0 or image_height <= 0 or number_slices <= 0 or pixel_spacing_mm <= 0 or slice_thickness_mm <= 0 or bits_allocated_voxel <= 0 or available_memory_mib <= 0:
    print("Invalid dataset parameters.")
else:
    print("Dataset parameters are valid.")    
    total_voxel = image_width * image_height * number_slices
    bytes_per_voxel = bits_allocated_voxel/ 8
    dataset_size_mib = (total_voxel * bytes_per_voxel)/ 1024**2
    pixel_area_mm2 = pixel_spacing_mm ** 2
    voxel_volume_mm3 = pixel_area_mm2 * slice_thickness_mm
    if slice_thickness_mm <= 1.0:
        print("thin slices")
    elif slice_thickness_mm <= 3.0:
        print("medium slices")    
    else:
        print("thick slices")    
    if not (image_modality == "CT" or image_modality == "MRI"):
            print("Warning: Unsupported imaging modality.")
    if image_width != image_height:
            print("Warning: Non-square image.")     
    if not (bits_allocated_voxel == 8 or bits_allocated_voxel ==16):
            print("Warning: Unsupported bit depth.") 
    if available_memory_mib < dataset_size_mib:
            print("Warning: Insufficient memory.") 
    is_compatible = (
        (image_modality == "CT" or image_modality == "MRI")
        and image_width == image_height
        and (bits_allocated_voxel == 8 or bits_allocated_voxel == 16)
        and available_memory_mib >= dataset_size_mib
    )                         
    if is_compatible:
        print("Dataset is compatible with the processing pipeline.")
    else:
        print("Dataset is not compatible with the processing pipeline.")

print("\n=====DATASET QUALITY REPORT=====")


print(f"Total voxel: {total_voxel}")
print(f"Bytes per voxel: {bytes_per_voxel:.2f}bytes ")
print(f"Dataset size: {dataset_size_mib:.2f}MiB")
print(f"Pixel area: {pixel_area_mm2:.3f}mm²")
print(f"Voxel volume: {voxel_volume_mm3:.3f}mm³")


print("\n=================================\n")