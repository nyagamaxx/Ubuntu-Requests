# Ubuntu-Inspired Image Fetcher 🌍

> "I am because we are." - Ubuntu Philosophy  

This project is inspired by the Ubuntu principle of **community, respect, and sharing**.  
It fetches images from the internet, organizes them in one folder, and handles errors gracefully.

---

## ✨ Features
- Download single or multiple image URLs
- Creates a `Fetched_Images/` directory if not present
- Prevents downloading duplicate images (via hash check)
- Skips files that are not images
- Error handling for network and HTTP issues

---

## 📦 Requirements
- Python 3.x  
- `requests` library  

Install dependencies:
```bash
pip install requests
```

---

## 🚀 Usage
Run the program:
```bash
python ubuntu_image_fetcher.py
```

Example input:
```
Enter one or more image URLs (separate with spaces): 
https://example.com/photo1.jpg https://example.com/photo2.png
```

Images will be saved in the **Fetched_Images/** folder.

---

## 🔒 Safety Precautions
When downloading from unknown sources:
- Validate content type (`Content-Type` headers).
- Prevent duplicates using hashing.
- Limit download size (not implemented, but recommended).
- Be cautious of malicious files disguised as images.

---

## 📝 Ubuntu Values
- **Community**: Connects to the global web.  
- **Respect**: Handles errors without crashing.  
- **Sharing**: Organizes resources for collective appreciation.  

---

## 📌 Challenge Extensions Implemented
- ✅ Handle multiple URLs at once  
- ✅ Skip non-image content types  
- ✅ Prevent duplicate downloads with hashing  
- ✅ HTTP headers checked before saving  
