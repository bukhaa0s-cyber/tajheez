/* Web config from Firebase console > Project settings > Your apps.
   These values are public identifiers, not secrets: firestore.rules is what protects the data. */
const FIREBASE_CONFIG={apiKey:'AIzaSyBkApEqaR686Q4aL3ENnBNPQol2uZOP3Cw',authDomain:'tajheez-f5075.firebaseapp.com',projectId:'tajheez-f5075',storageBucket:'tajheez-f5075.firebasestorage.app',messagingSenderId:'397141326175',appId:'1:397141326175:web:394ce6f86b027cea54deea'};
/* For notifications when the app is closed: Project settings > Cloud Messaging > Web Push certificates */
const VAPID_KEY='BB4o8725rpOrxX-nMKrtGb7wVNzSf6whudVK60U6DhzI3NnuEDfXzqGn8YeLMefUYtjFYu5gPxN_T3LGljUYZT0';
/* Address of the free notification sender in worker/ */
const PUSH_URL='https://tajheez-push.bukhaa0s.workers.dev/';
/* The main supervisor's Google address. firestore.rules has the same one, and the rules decide */
const OWNER_EMAIL='bukhaa0s@gmail.com';
