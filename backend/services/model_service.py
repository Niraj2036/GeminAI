from agents.model_loader_agent import model_loader_agent
from agents.geometry_agent import geometry_agent
from agents.scene_assembly_agent import assemble_scene
from utils.parallel_executor import run_parallel_agents


def create_model_pipeline(scene_json, image_path,generated):

    # FIX: support both dict and list
    if isinstance(scene_json, list):
        components = scene_json
        scene_info = {}
    else:
        components = scene_json.get("components", [])
        scene_info = scene_json.get("scene", {})
    
    models, geometry = run_parallel_agents(
        model_loader_agent,
        geometry_agent,
        components,
        image_path, 
        generated
    )

    base_model = None

    generated_component={"generated":{"status":"loaded"},"geometry":{},"id":"base_metal","materialOverrides":{"color":"#b8932a","metal":"silver","metalType":"gold_14k"},"model_path":generated,"name":"base_metal","placement":{},"render_type":"model","transform":{"position":[0,0,0],"rotation":[0,0,0],"scale":0.55}}
    components.append(generated_component)

    final_scene = assemble_scene(base_model, models)

    return {
        "scene": scene_info,
        "components": components,
        "output": {
            "status": "completed",
            "base_model": base_model,
            "final_glb": final_scene
        }
    }