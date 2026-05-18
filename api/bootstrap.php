<?php
declare(strict_types=1);

header('Content-Type: application/json; charset=utf-8');

require_once dirname(__DIR__) . '/vendor/autoload.php';

use PHPMailer\PHPMailer\PHPMailer;
use PHPMailer\PHPMailer\Exception as MailException;

function jsonResponse(bool $success, string $message, int $code = 200): void
{
    http_response_code($code);
    echo json_encode([
        'success' => $success,
        'message' => $message,
    ], JSON_UNESCAPED_UNICODE);
    exit;
}

function loadMailConfig(): array
{
    $path = dirname(__DIR__) . '/config/mail.config.php';
    if (!is_readable($path)) {
        jsonResponse(false, 'Configuration mail manquante (config/mail.config.php).', 500);
    }
    $config = require $path;
    if (empty($config['smtp_pass']) || $config['smtp_pass'] === 'VOTRE_MOT_DE_PASSE_APPLICATION') {
        jsonResponse(false, 'Configurez config/mail.config.php (mot de passe SMTP).', 500);
    }
    return $config;
}

function createMailer(array $config): PHPMailer
{
    $mail = new PHPMailer(true);
    $mail->CharSet = 'UTF-8';
    $mail->isSMTP();
    $mail->Host       = $config['smtp_host'];
    $mail->SMTPAuth   = true;
    $mail->Username   = $config['smtp_user'];
    $mail->Password   = $config['smtp_pass'];
    $mail->SMTPSecure = $config['smtp_secure'];
    $mail->Port       = (int) $config['smtp_port'];
    $mail->setFrom($config['from_email'], $config['from_name']);
    return $mail;
}

function sanitize(string $value, int $max = 5000): string
{
    return mb_substr(trim(strip_tags($value)), 0, $max);
}

function isValidEmail(string $email): bool
{
    return (bool) filter_var($email, FILTER_VALIDATE_EMAIL);
}

function checkHoneypot(): void
{
    if (!empty($_POST['website'] ?? '')) {
        jsonResponse(false, 'Requête refusée.', 400);
    }
}
