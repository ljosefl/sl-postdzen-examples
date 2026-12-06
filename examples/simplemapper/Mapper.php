<?php

class Mapper {
    public static function map(array $data): DTO {
        return new DTO(
            (int) $data['id'],
            $data['name']
        );
    }
}