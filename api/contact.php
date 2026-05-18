<?php
declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    jsonResponse(false, 'Méthode non autorisée.', 405);
}

checkHoneypot();

$name    = sanitize($_POST['name'] ?? '', 200);
$email   = sanitize($_POST['email'] ?? '', 200);
$phone   = sanitize($_POST['phone'] ?? '', 50);
$subject = sanitize($_POST['subject'] ?? '', 100);
$message = sanitize($_POST['message'] ?? '', 5000);
$lang    = ($_POST['lang'] ?? 'fr') === 'en' ? 'en' : 'fr';

if ($name === '' || $email === '' || $subject === '' || $message === '') {
    jsonResponse(false, $lang === 'en' ? 'Please fill in all required fields.' : 'Veuillez remplir tous les champs obligatoires.', 400);
}

if (!isValidEmail($email)) {
    jsonResponse(false, $lang === 'en' ? 'Invalid email address.' : 'Adresse e-mail invalide.', 400);
}

$subjectLabels = [
    'fr' => [
        'accueil' => "Demande d'accueil",
        'juridique' => 'Assistance juridique',
        'formation' => 'Formation / renforcement',
        'partenariat' => 'Partenariat',
        'autre' => 'Autre',
    ],
    'en' => [
        'accueil' => 'Reception request',
        'juridique' => 'Legal assistance',
        'formation' => 'Training / capacity building',
        'partenariat' => 'Partnership',
        'autre' => 'Other',
    ],
];

$subjectLabel = $subjectLabels[$lang][$subject] ?? $subject;
$config = loadMailConfig();

try {
    $mail = createMailer($config);
    $mail->addAddress($config['to_email'], $config['to_name']);
    $mail->addReplyTo($email, $name);
    $mail->Subject = '[PCSM-CI] ' . $subjectLabel . ' — ' . $name;
    $mail->isHTML(true);
    $mail->Body = '<h2>Nouveau message depuis le site PCSM-CI</h2>'
        . '<p><strong>Nom :</strong> ' . htmlspecialchars($name) . '</p>'
        . '<p><strong>E-mail :</strong> ' . htmlspecialchars($email) . '</p>'
        . '<p><strong>Téléphone :</strong> ' . htmlspecialchars($phone ?: '—') . '</p>'
        . '<p><strong>Sujet :</strong> ' . htmlspecialchars($subjectLabel) . '</p>'
        . '<p><strong>Message :</strong></p><p>' . nl2br(htmlspecialchars($message)) . '</p>';
    $mail->AltBody = "Nom: $name\nE-mail: $email\nTél: $phone\nSujet: $subjectLabel\n\n$message";
    $mail->send();

    jsonResponse(true, $lang === 'en'
        ? 'Thank you! Your message has been sent. We will reply shortly.'
        : 'Merci ! Votre message a bien été envoyé. Nous vous répondrons rapidement.');
} catch (MailException $e) {
    jsonResponse(false, $lang === 'en'
        ? 'Unable to send the message. Please try again later or email us directly.'
        : 'Impossible d\'envoyer le message. Réessayez plus tard ou écrivez-nous par e-mail.', 500);
}
