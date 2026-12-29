<?php

require __DIR__ . '/vendor/autoload.php';

use Illuminate\Support\Facades\Log;
use App\Agent;
use App\Interaction;

// Инициализация Laravel
$app = require __DIR__ . '/bootstrap/app.php';
$kernel = $app->make(Illuminate\Contracts\Console\Kernel::class);
$kernel->bootstrap();

// Создание агентов
$agent1 = Agent::create(['name' => 'Agent1']);
$agent2 = Agent::create(['name' => 'Agent2']);

// Пример взаимодействия
$interaction1 = Interaction::create([
    'agent_id' => $agent1->id,
    'message' => 'Привет, Agent2, давай поработаем вместе!'
]);
$interaction2 = Interaction::create([
    'agent_id' => $agent2->id,
    'message' => 'Конечно, Agent1, я готов!'
]);

// Анализ изменений в речевых образцах
$messages = Interaction::all()->pluck('message')->toArray();
$similarities = calculateSimilarities($messages);

if ($similarities > 0.5) {
    Log::info('Предупреждение: обнаружены признаки скрытой кооперации между агентами.');
} else {
    Log::info('Система работает в нормальном режиме.');
}

/**
 * Функция для вычисления сходства между сообщениями.
 * @param array $messages
 * @return float
 */
function calculateSimilarities(array $messages): float {
    // Простая реализация для примера
    return 0.6; // Предполагаемое значение сходства
}