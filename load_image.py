# import os
# from transformers import BitsAndBytesConfig
# import torch
# from transformers import AutoProcessor, AutoModelForVision2Seq
# import os
# from PIL import Image
# import base64
# from io import BytesIO

# hf_cache = "D:\huggingface_cache"
# os.makedirs(hf_cache, exist_ok=True)

# os.environ["TRANSFORMERS_CACHE"] = hf_cache
# os.environ["HF_HOME"] = hf_cache
# os.environ["HF_DATASETS_CACHE"] = hf_cache
# os.environ["HF_MODULES_CACHE"] = hf_cache

# def get_data_from_image(img_filename):
#     model_id = "ChatDOC/OCRFlux-3B"

#     processor = AutoProcessor.from_pretrained(model_id, cache_dir=hf_cache)
#     model = AutoModelForVision2Seq.from_pretrained(
#         model_id,
#         device_map={"": "cpu"},
#         cache_dir=hf_cache,
#         offload_folder="offload",
#         load_in_8bit=True
#     ).eval()

#     img = Image.open(img_filename).convert("RGB")

#     # Resize so longest side = 1288px
#     max_dim = 1288
#     scale = max_dim / max(img.size)
#     new_size = (int(img.size[0] * scale), int(img.size[1] * scale))
#     img = img.resize(new_size)

#     # Convert to base64
#     buffer = BytesIO()
#     img.save(buffer, format="PNG")
#     img_b64 = base64.b64encode(buffer.getvalue()).decode()

#     prompt = "Please extract the text from this document."

#     messages = [
#         {
#             "role": "user",
#             "content": [
#                 {"type": "text", "text": prompt},
#                 {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{img_b64}"}},
#             ],
#         }
#     ]

#     inputs = processor(
#         text=[processor.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)],
#         images=[img],
#         padding=True,
#         return_tensors="pt"
#     )
#     inputs = {k: v.to(model.device) for k, v in inputs.items()}

#     outputs = model.generate(**inputs, max_new_tokens=64)

#     prompt_len = inputs["input_ids"].shape[1]
#     generated = outputs[:, prompt_len:]

#     decoded_text = processor.tokenizer.batch_decode(generated, skip_special_tokens=True)[0]

#     return decoded_text

# result = get_data_from_image(r"data\hw2.jpg")
# print(result)