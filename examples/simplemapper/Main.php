<?php

require_once 'DTO.php';
require_once 'Mapper.php';

use PhpParser\ParserFactory;
use PhpParser\PrettyPrinter\Standard;

$parser = (new ParserFactory)->create(ParserFactory::ONLY_PHP7);
$prettyPrinter = new Standard();

$code = <<<PHP
class DTO {
    public function __construct(
        private int \$id,
        private string \$name
    ) {}
}
PHP;

$stmts = $parser->parse($code);
echo $prettyPrinter->prettyPrintFile($stmts);

$data = [
    'id' => 1,
    'name' => 'Test Name'
];

$mapper = Mapper::map($data);
echo $mapper->getId(); // Выводит ID
echo $mapper->getName(); // Выводит имя