print(' ')

print('██      █████  ██   ██ ██    ██  █████ ██   ██ ██ ██    ██  ██████ ') 
print('██     ██   ██ ██   ██ ███   ██ ██     ██   ██ ██ ███   ██ ██      ')
print('██     ███████ ██   ██ ██ █  ██ ██     ███████ ██ ██ █  ██ ██  ████') 
print('██     ██   ██ ██   ██ ██  █ ██ ██     ██   ██ ██ ██  █ ██ ██    ██') 
print('██████ ██   ██  █████  ██   ███  █████ ██   ██ ██ ██   ███  ██████ ') 

print(' ')


from MAS.config import  ROOT
import os
import tensorflow as tf
import torch


print("GPU CHECK")
print("███████████████████████████████████████████████████████████")

if  tf.test.is_built_with_cuda():
	print("Tensorflow is working with GPU ☺")
else :
	("TENSORFLOW NOT WORKING WITH GPU ☺")

print(" ")

if torch.cuda.is_available():
	print("Torch is working with GPU")
else: 
	("TORCH NOT WORKING ON GPU")

print("███████████████████████████████████████████████████████████")


print("CHECKING IF MODELS ARE DOWNLOADED")



from MAS.models_download import ensure_models
ensure_models(ROOT)  # Zenodo (doi:10.5281/zenodo.24935942), checksum-verified; Google Drive as fallback
