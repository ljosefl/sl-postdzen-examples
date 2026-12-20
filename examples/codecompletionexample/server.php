<?php

require __DIR__.'/vendor/autoload.php';
$app = require_once __DIR__.'/bootstrap/app.php';
$kernel = $app->make(Illuminate\Contracts\Http\Kernel::class);

$server = new Symfony\Component\HttpKernel\HttpServer(HttpServer::class, new Symfony\Component\HttpKernel\Controller\ArgumentResolver());
$server->run();