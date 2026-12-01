const mongoose = require('mongoose');

const commentSchema = new mongoose.Schema({
  author: { type: String, required: true, trim: true },
  body: { type: String, required: true, minlength: 1, maxlength: 1000 },
  createdAt: { type: Date, default: Date.now }
});

const postSchema = new mongoose.Schema({
  title: {
    type: String,
    required: [true, 'Title is required'],
    minlength: 3,
    maxlength: 150
  },
  slug: {
    type: String,
    required: true,
    unique: true,
    lowercase: true
  },
  category: {
    type: String,
    enum: ['Tech', 'Database', 'Backend', 'General'],
    default: 'General'
  },
  content: { type: String, required: true },
  comments: [commentSchema],
  createdAt: { type: Date, default: Date.now }
});

const Post = mongoose.model('Post', postSchema);
module.exports = { Post };
