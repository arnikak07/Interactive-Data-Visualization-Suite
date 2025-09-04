# CS661 : Big Data Visual Analytics

# Assignment 1

## Authors:
- Group No: 52
- Aditya Azad - 241110002 - MTech CSE Y24
- Arnika Kaithwas - 241110011 - MTech CSE Y24

## Our Setup:
- Python 3.13+
- VTK 9.4+

# Due to upload space constraint, we have excluded the input files from the upload zip. 
# Please import the input files in the current directory before proceeding any further.

# Question 1 - 2D Isocontour Extraction:
- The default `<INPUT_FILE.vti>` is "Isabel_2D.vti".
- The default `<ISO_VALUE>` is 350.
- The default `<OUTPUT_FILE.vtp>` is "Contour.vtp".

## Usage:
```bash
python Source_1.py --input INPUT_FILE.vti --isovalue ISO_VALUE --output OUTPUT_FILE.vtp
```

## Example:
```bash
python Source_1.py --input Isabel_2D.vti --isovalue 350 --output output.vtp
```

# Question 2 - 3D Volume Rendering:
- The default `<INPUT_FILE.vti>` is "Isabel_3D.vti".
- The default `<phong>` is off.

## Usage:
```bash
python Source_2.py --input INPUT_FILE.vti --phong[OPTIONAL]
```
## Example without Phong shading:
``` bash
python Source_2.py --input Isabel_3D.vti
```

## Example with Phong shading:
```bash
python Source_2.py --input Isabel_3D.vti --phong
```