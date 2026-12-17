<!-- Svelte компонент для отображения моделей и их удаления -->
<script>
    export let models = [];
    let filteredModels = [];

    $: filteredModels = models.filter(model => !model.isDuplicate);
</script>

<style>
    .model { padding: 10px; border: 1px solid #ccc; margin: 10px; }
    .model.duplicate { background-color: #ffcccc; }
</style>

<div>
    <h1>AI Models</h1>
    <div class="model {model.isDuplicate ? 'duplicate' : ''}" on:click="{() => deleteModel(model)}" {model} key={model.name} {model.size}>
        {model.name} ({model.size})
    </div>
</div>

<script>
    function deleteModel(model) {
        console.log(`Deleting model ${model.name}`);
    }
</script>