<?php
declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    jsonResponse(false, 'Méthode non autorisée.', 405);
}

checkHoneypot();

$email = sanitize($_POST['email'] ?? $_POST['newsletter-email'] ?? '', 200);
$lang  = ($_POST['lang'] ?? 'fr') === 'en' ? 'en' : 'fr';

if ($email === '' || !isValidEmail($email)) {
    jsonResponse(false, $lang === 'en' ? 'Please enter a valid email address.' : 'Veuillez saisir une adresse e-mail valide.', 400);
}

$dataDir = dirname(__DIR__) . '/data';
$file    = $dataDir . '/newsletter-subscribers.csv';

if (!is_dir($dataDir)) {
    mkdir($dataDir, 0755, true);
}

$exists = false;
if (is_readable($file)) {
    $lines = file($file, FILE_IGNORE_NEW_LINES | FILE_SKIP_EMPTY_LINES);
    foreach ($lines as $line) {
        if (strcasecmp(trim($line), $email) === 0) {
            $exists = true;
            break;
        }
    }
}

if (!$exists) {
    $isNew = !file_exists($file);
    $fp = fopen($file, 'a');
    if ($fp) {
        if ($isNew) {
            fputcsv($fp, ['email', 'date', 'ip'], ';');
        }
        fputcsv($fp, [$email, date('c'), $_SERVER['REMOTE_ADDR'] ?? ''], ';');
        fclose($fp);
    }
}

$config = loadMailConfig();

try {
    $mail = createMailer($config);
    $mail->addAddress($config['to_email'], $config['to_name']);
    $mail->Subject = '[PCSM-CI] Nouvelle inscription newsletter';
    $mail->isHTML(true);
    $mail->Body = '<p>Nouvelle inscription à la newsletter : <strong>' . htmlspecialchars($email) . '</strong></p>'
        . '<p>Date : ' . date('d/m/Y H:i') . '</p>';
    $mail->AltBody = "Newsletter: $email\n" . date('c');
    $mail->send();

    jsonResponse(true, $lang === 'en'
        ? 'Thank you for subscribing to our newsletter!'
        : 'Merci pour votre inscription à notre newsletter !');
} catch (MailException $e) {
    jsonResponse(false, $lang === 'en'
        ? 'Subscription could not be completed. Please try again later.'
        : 'Inscription impossible. Réessayez plus tard.', 500);
}
