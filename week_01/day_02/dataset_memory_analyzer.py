image_modality = input("type image modality: ")
image_width = int(input("type image width: "))
image_height = int(input("type image height: "))
number_slices = int(input("type number of slices: "))
bits_allocated_voxel = int(input("type bite alloced per voxel: "))
pixel_spacing = float(input("type pixel spacing: "))
batch_size = int(input("type batch size: "))
available_memory_mb = float(input("type available memory in MiB: "))

#calculations 
total_voxel = image_height * image_width * number_slices
bytes_voxel = bits_allocated_voxel / 8
datasize_mb = (total_voxel * bytes_voxel) / 1024**2
pixel_area = pixel_spacing**2
complete_batches = number_slices // batch_size
remaining_slice = number_slices % batch_size
total_required_batches = (number_slices + batch_size -1) // batch_size
full_batch_size = (image_width * image_height * batch_size * bytes_voxel) / 1024**2

#logical operation 
is_modality = image_modality == "CT" or image_modality == "MRI"
is_square = image_width==image_height
is_bit_allocation = bits_allocated_voxel == 16 or bits_allocated_voxel == 32
is_batch_size = full_batch_size <= available_memory_mb
compatibility = is_modality and is_square and is_bit_allocation and is_batch_size

#display
print("\n=====DATASET MEMORY ANALYZER=====\n")

print(f"Modality: {image_modality}")
print(f"Image dimensions: {image_width}x {image_height}")
print(f"Number of slices: {number_slices}")

print("\n---Dataset Information---\n")
print(f"Total voxel: {total_voxel}")
print(f"Bytes per voxel: {bytes_voxel:.1f}")
print(f"Dataset size: {datasize_mb:.2f}MiB")
print(f"Pixel area: {pixel_area:.2f}mm²")

print("\n---Batch processing---\n")
print(f"Complete batches: {complete_batches}")
print(f"Remaining slices: {remaining_slice}")
print(f"Total required batches: {total_required_batches}")
print(f"Full batch size: {full_batch_size:.2f}MiB")
print(f"Avialable memory: {available_memory_mb:.2f}MiB")

print("\n---Compatibility checks---\n")
print(f"Supported modality: {is_modality}")
print(f"Square image: {is_square}")
print(f"Supported bit depht: {is_bit_allocation}")
print(f"Sufficient memory: {is_batch_size}")
print(f"Overall competability: {compatibility}")


print("\n=====================\n")
