<?php
/**
 * Copiez ce fichier en mail.config.php et renseignez vos identifiants SMTP.
 * Pour Gmail : activez la validation en 2 étapes puis créez un « mot de passe d'application ».
 */
return [
    'smtp_host'   => 'smtp.gmail.com',
    'smtp_port'   => 587,
    'smtp_secure' => 'tls',
    'smtp_user'   => 'Plateformemigrations.ci@gmail.com',
    'smtp_pass'   => 'VOTRE_MOT_DE_PASSE_APPLICATION',
    'from_email'  => 'Plateformemigrations.ci@gmail.com',
    'from_name'   => 'PCSM-CI — Site web',
    'to_email'    => 'Plateformemigrations.ci@gmail.com',
    'to_name'     => 'PCSM-CI',
];
