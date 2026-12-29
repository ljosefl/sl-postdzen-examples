<?php

namespace App;

use Illuminate\Database\Eloquent\Model;

class Interaction extends Model
{
    protected $fillable = ['agent_id', 'message'];

    public function agent()
    {
        return $this->belongsTo(Agent::class);
    }
}