import cadquery as cq
import os
import logging

logger = logging.getLogger(__name__)

class CarGenerator:
    def __init__(self, data_folder=None):
        self.output_folder = data_folder or os.getenv("DATA_FOLDER", "/data")
        os.makedirs(self.output_folder, exist_ok=True)

    def generate_and_save(self, params: dict, job_id: str) -> str:
        """
        Generates the CAD model based on params and saves STL.
        Returns the filename.
        """
        try:
            length = params.get('length', 180.0)
            body_rad = params.get('body_radius', 15.0)
            wing_span = params.get('wing_span', 60.0)
            wing_angle = params.get('wing_angle', 10.0)
            
            # 1. Fuselage
            fuselage = (cq.Workplane("YZ")
                        .workplane(offset=-length/2)
                        .circle(body_rad * 0.6) # Nose
                        .workplane(offset=length)
                        .circle(body_rad)       # Rear
                        .loft(combine=True))

            # 2. Canister Housing
            canister_hole = (cq.Workplane("YZ")
                             .workplane(offset=length/2 - 2) 
                             .circle(9.5) 
                             .extrude(-55)) 
            
            body_with_hole = fuselage.cut(canister_hole)

            # 3. Wings
            wing_shape = (cq.Workplane("XY").rect(15, wing_span).extrude(3))
            
            front_wing = (wing_shape
                          .translate(( -length/2 + 10, 0, -body_rad + 3))
                          .rotate((0,0,0), (0,1,0), wing_angle))

            rear_wing = (wing_shape
                         .translate(( length/2 - 10, 0, body_rad + 10))
                         .rotate((0,0,0), (0,1,0), -wing_angle))

            final_car = body_with_hole.union(front_wing).union(rear_wing)

            # Export
            filename = f"car_{job_id}.stl"
            file_path = os.path.join(self.output_folder, filename)
            cq.exporters.export(final_car, file_path)
            
            return filename

        except Exception as e:
            logger.error(f"CAD Generation failed: {e}")
            raise e