import vtk # The Visualization Toolkit
import argparse # Reading command-line arguments

# Linear interpolation : Formula is the same as mentioned in the slides
def interpolate(p1, p2, v1, v2, isovalue):
    if v1 == v2:
        return p1  # Avoid division by zero
    return ((v1 - isovalue) / (v1 - v2)) * (p2 - p1) + p1

def extract_isocontour(input_filename, isovalue, output_filename):
    # Reading the input VTI file
    reader = vtk.vtkXMLImageDataReader() 
    reader.SetFileName(input_filename)
    reader.Update()
    
    image_data = reader.GetOutput() # Read the image features
    dims = image_data.GetDimensions() # Dimensions of the image grid.
    spacing = image_data.GetSpacing() # Spacing of the image grid.
    origin = image_data.GetOrigin() # Origin of the image grid.
    
    contour_polydata = vtk.vtkPolyData() # Store the output points and lines
    points = vtk.vtkPoints() # Stores the coordinates of the contour points.
    lines = vtk.vtkCellArray() # Stores the lines that connect these points.
    
    z_index = image_data.GetExtent()[4]  # Ensuring we are accessing the correct slice
    
    # Iterate over each cell in the 2D grid
    for i in range(dims[0] - 1):
        for j in range(dims[1] - 1):
            # Accessing the corner points
            p1 = image_data.GetScalarComponentAsDouble(i, j, z_index, 0)
            p2 = image_data.GetScalarComponentAsDouble(i+1, j, z_index, 0)
            p3 = image_data.GetScalarComponentAsDouble(i+1, j+1, z_index, 0)
            p4 = image_data.GetScalarComponentAsDouble(i, j+1, z_index, 0)

            # The list that stores which edges are intersected by the isocontour line
            edges = []
            
            # If the scalar values on the edge (p1 and p2) straddle the isovalue then compute the intersection point between p1 and p2.
            if (p1 < isovalue and p2 >= isovalue) or (p2 < isovalue and p1 >= isovalue):
                x = interpolate(i, i+1, p1, p2, isovalue)
                y = origin[1] + j * spacing[1]
                edges.append(points.InsertNextPoint(x, y, 0))
                
            # If the scalar values on the edge (p2 and p3) straddle the isovalue then compute the intersection point between p2 and p3.
            if (p2 < isovalue and p3 >= isovalue) or (p3 < isovalue and p2 >= isovalue):
                x = origin[0] + (i + 1) * spacing[0]
                y = interpolate(j, j+1, p2, p3, isovalue)
                edges.append(points.InsertNextPoint(x, y, 0))

            # If the scalar values on the edge (p3 and p4) straddle the isovalue then compute the intersection point between p3 and p4.
            if (p3 < isovalue and p4 >= isovalue) or (p4 < isovalue and p3 >= isovalue):
                x = interpolate(i, i+1, p4, p3, isovalue)
                y = origin[1] + (j + 1) * spacing[1]
                edges.append(points.InsertNextPoint(x, y, 0))

            # If the scalar values on the edge (p1 and p4) straddle the isovalue then compute the intersection point between p1 and p4.
            if (p4 < isovalue and p1 >= isovalue) or (p1 < isovalue and p4 >= isovalue):
                x = origin[0] + i * spacing[0]
                y = interpolate(j, j+1, p1, p4, isovalue)
                edges.append(points.InsertNextPoint(x, y, 0))
            
            # Connect the points to form contour segments
            if len(edges) == 2:
                line = vtk.vtkLine()
                line.GetPointIds().SetId(0, edges[0])
                line.GetPointIds().SetId(1, edges[1])
                lines.InsertNextCell(line)
    
    # Store points and lines in polydata
    contour_polydata.SetPoints(points)
    contour_polydata.SetLines(lines)
    
    # Write the output file
    writer = vtk.vtkXMLPolyDataWriter()
    writer.SetFileName(output_filename)
    writer.SetInputData(contour_polydata)
    writer.Write()
    
    print("Isocontour extracted and saved to", output_filename)

if __name__ == "__main__":
    # Add arguments for input, isovalue, and output file
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="Isabel_2D.vti", help="Input VTI file")
    parser.add_argument("--isovalue",  type=float, default=350, help="Isovalue for contour extraction")
    parser.add_argument("--output", default="Contour.vtp", help="Output VTP file to save the extracted isocontour")
    args = parser.parse_args() # Parse the inputs

    extract_isocontour(args.input, args.isovalue, args.output)