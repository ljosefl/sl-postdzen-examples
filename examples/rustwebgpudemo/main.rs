// Этот файл является точкой входа для проекта. Он инициализирует веб-окружение и запускает движок на Rust с использованием WebGPU для отрисовки 3D-сцены.
use wasm_bindgen::prelude::*;
use webgpu::{Device, Queue, Surface, SwapChain, Adapter, Instance, SurfaceConfiguration};

#[wasm_bindgen]
pub fn initialize_webgpu(canvas_id: &str) -> Result<(), JsError> {
    // Инициализация веб-окружения
    let instance = Instance::new(None);
    let surface = Surface::from_canvas_id(&instance, canvas_id);

    // Получение адаптера и устройства
    let adapter = instance.request_adapter(&AdapterDescriptor::default())?;
    let (device, queue) = adapter.request_device(&DeviceDescriptor::default(), None)?;

    // Настройка конфигурации поверхности
    let surface_config = SurfaceConfiguration::new(&surface, 800, 600, SurfaceFormat::Bgra8UnormSrgb);
    surface.configure(&device, &surface_config);

    // Создание swap chain
    let swap_chain = device.create_swap_chain(&surface, &surface_config);

    // Отрисовка сцены
    render_frame(&device, &queue, &swap_chain);

    Ok(())
}

fn render_frame(device: &Device, queue: &Queue, swap_chain: &SwapChain) {
    // Простая отрисовка сцены
    let frame = swap_chain.get_current_frame();
    let view = frame.output.view();
    queue.submit_render_pass(&[view], |pass| {
        pass.clear_color([0.0, 0.0, 0.0, 1.0]);
    });
}