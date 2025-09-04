import vtk # The Visualization Toolkit
import argparse # Reading command-line arguments

def render_volume(input_file, use_phong):
    # Reading the input VTI file
    reader = vtk.vtkXMLImageDataReader()
    reader.SetFileName(input_file)
    reader.Update()
    
    # Transfer functions
    color_tf = vtk.vtkColorTransferFunction() # Create a color transfer function
    opacity_tf = vtk.vtkPiecewiseFunction() # Create an opacity transfer function
    
    # Define the color transfer function with RGB values based on scalar data
    color_tf.AddRGBPoint(-4931.54, 0.0, 1.0, 1.0) # For the scalar value -4931.54, the corresponding color will be (0.0, 1.0, 1.0), which is cyan.
    color_tf.AddRGBPoint(-2508.95, 0.0, 0.0, 1.0)  # For the scalar value -2508.95, the corresponding color will be (0.0, 0.0, 1.0), which is blue.
    color_tf.AddRGBPoint(-1873.9, 0.0, 0.0, 0.5)   # For the scalar value -1873.9, the corresponding color will be (0.0, 0.0, 0.5), which is dark blue.
    color_tf.AddRGBPoint(-1027.16, 1.0, 0.0, 0.0)  # For the scalar value -1027.16, the corresponding color will be (1.0, 0.0, 0.0), which is red.
    color_tf.AddRGBPoint(-298.031, 1.0, 0.4, 0.0)  # For the scalar value -298.031, the corresponding color will be (1.0, 0.4, 0.0), which is orange.
    color_tf.AddRGBPoint(2594.97, 1.0, 1.0, 0.0)   # For the scalar value 2594.97, the corresponding color will be (1.0, 1.0, 0.0), which is yellow.

    
    # Opacity transfer function
    opacity_tf.AddPoint(-4931.54, 1.0) # Full opacity at the lower scalar value
    opacity_tf.AddPoint(101.815, 0.002) # Nearly transparent for mid-range values
    opacity_tf.AddPoint(2594.97, 0.0) # Fully transparent at the higher scalar value
    
    # Volume properties
    volume_property = vtk.vtkVolumeProperty() # Create volume property object
    volume_property.SetColor(color_tf) # Set the color transfer function
    volume_property.SetScalarOpacity(opacity_tf) # Set the opacity transfer function
    
    # If Phong shading is enabled, configure the volume properties for shading
    if use_phong:
        volume_property.ShadeOn() # Enable shading
        volume_property.SetAmbient(0.5) # Set ambient light intensity
        volume_property.SetDiffuse(0.5) # Set diffuse light intensity
        volume_property.SetSpecular(0.5)  # Set specular light intensity
    
    # Mapper and volume
    mapper = vtk.vtkSmartVolumeMapper() # Create a volume mapper
    mapper.SetInputConnection(reader.GetOutputPort())  # Set the input connection to the reader's output
    

    volume_actor = vtk.vtkVolume() # Create the volume actor that holds the rendered volume data
    volume_actor.SetMapper(mapper) # Set the volume mapper to the actor
    volume_actor.SetProperty(volume_property) # Set the volume properties to the actor
    
    # Outline
    outline = vtk.vtkOutlineFilter() # Outline Filter
    outline.SetInputConnection(reader.GetOutputPort()) # Set input to the reader's output
    outline_mapper = vtk.vtkPolyDataMapper() # Mapper for the outline
    outline_mapper.SetInputConnection(outline.GetOutputPort()) # Set the output of the outline filter
    outline_actor = vtk.vtkActor() # Create an actor to display the outline
    outline_actor.SetMapper(outline_mapper) # Set the mapper for the outline actor
    
    # Renderer setup
    renderer = vtk.vtkRenderer()  # Create the renderer
    render_window = vtk.vtkRenderWindow() # Create the render window
    render_window.SetSize(1000, 1000) # Set the size of the render window as mentioned in the assignment
    render_window.AddRenderer(renderer) # Add the renderer to the render window
    
    renderer.AddVolume(volume_actor) # Add the volume actor to the renderer
    renderer.AddActor(outline_actor) # Add the outline actor to the renderer
    # renderer.SetBackground(1, 1, 1) # White background - As per preview in the assignment
    renderer.SetBackground(0.8, 0.8, 0.8)  # Grey background - For better visualising
    
    # Start rendering
    render_window.Render()  # Render the window
    iren = vtk.vtkRenderWindowInteractor() # Create an interactor to allow user interaction with the render window
    iren.SetRenderWindow(render_window) # Set the render window for the interactor
    iren.Start() # Start the interactive rendering loop

if __name__ == "__main__":
    parser = argparse.ArgumentParser() # Commandline argument parser
    parser.add_argument("--input", default="Isabel_3D.vti", help="Input 3D VTI file") # Argument for input file (default is "Isabel_3D.vti")
    parser.add_argument("--phong", action='store_true', help="Enable Phong shading") # Argument to enable Phong shading if specified
    args = parser.parse_args() # Parse the inputs
    render_volume(args.input, args.phong) # Call the render_volume function