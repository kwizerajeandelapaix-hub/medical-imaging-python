image_modality = input("type image modality: ")
image_width = int(input("type image width: "))
image_height = int(input("type image height: "))
number_slices = int(input("type number of slices: "))
bits_allocated_voxel = int(input("type bits allocated per voxel: "))
slice_thickness = float(input("type slice thickness: "))
processing_batch_size = int(input("type processing batch size: "))

# Storage calculations
total_voxels = image_width * image_height * number_slices
bytes_per_voxel = bits_allocated_voxel /8
total_bytes = total_voxels * bytes_per_voxel
storage_mib = total_bytes / (1024**2)
storage_gib = total_bytes / (1024**3)

# Batch processing calculations
complete_batches = number_slices // processing_batch_size
remaining_slices = number_slices % processing_batch_size
total_batches = (number_slices + processing_batch_size - 1) // processing_batch_size

# Image compatibility checks
is_square = image_width == image_height
is_supported_modality = image_modality == "CT" or image_modality == "MRI"
is_valid_thickness = slice_thickness <= 2
is_supported_bit_depth = bits_allocated_voxel == 8 or bits_allocated_voxel == 16
is_compatible = is_square and is_supported_modality and is_valid_thickness and is_supported_bit_depth

# Display results
print("\n===== MEDICAL IMAGE STORAGE REPORT =====\n")

print(f"Image modality: {image_modality}")
print(f"Image dimensions: {image_width} x {image_height}")
print(f"Number of slices: {number_slices}")

print("\n--- Storage information ---\n")

print(f"Total voxels: {total_voxels}")
print(f"Bytes per voxel: {bytes_per_voxel:.1f}")
print(f"Total bytes: {total_bytes:.1f}")
print(f"Storage: {storage_mib:.2f} MiB")
print(f"Storage: {storage_gib:.3f} GiB")

print("\n--- Batch processing ---\n")

print(f"Complete batches: {complete_batches}")
print(f"Remaining slices: {remaining_slices}")
print(f"Total batches required: {total_batches}")

print("\n--- Compatibility checks ---\n")

print(f"Square image: {is_square}")
print(f"Supported modality: {is_supported_modality}")
print(f"Valid slice thickness: {is_valid_thickness}")
print(f"Supported bit depth: {is_supported_bit_depth}")

print(f"\nOverall compatibility: {is_compatible}")

print("\n========================================")
